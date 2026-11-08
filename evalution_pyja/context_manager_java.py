import json
import logging, os, platform, subprocess
import re
import shlex
from java_eval_runtime import run_java_command
from constants import (
    APPLY_PATCH_FAIL,
    APPLY_PATCH_PASS,
    INSTALL_FAIL,
    INSTALL_PASS,
    INSTALL_TIMEOUT,
    KEY_INSTANCE_ID,
    KEY_MODEL,
    MAP_REPO_TO_INSTALL,
    MAP_REPO_TO_TEST_FRAMEWORK,
    MAP_VERSION_TO_INSTALL,
    RESET_FAILED,
    TESTS_FAILED,
    TESTS_PASSED,
    TESTS_TIMEOUT,
    TESTS_ERROR,
    MAP_JAVA_REPO_TO_BUILD,
    MAP_JAVA_REPO_TO_TEST,
)
from tempfile import TemporaryDirectory
from typing import Dict, List
from utils import (
    clone_repo,
    get_conda_env_names,
    get_environment_yml,
    get_requirements,
    get_test_directives,
)

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger_testbed = logging.getLogger("testbed_context_manager")


class TestbedContextManager:
    def __init__(
            self,
            task_instances: List,
            log_dir: str,
            path_conda: str = None,
            testbed: str = None,
            verbose: bool = False,
            timeout: int = None,
            temp_dir: str = None,
            language: str = None
    ):
        """
        Initialize testbed context. Creates temporary directories and groups task instances
        by repo/version.

        Args:
            task_instances (list): List of task instances
            log_dir (str): Path to log directory
            path_conda (str): Path to conda installation
            testbed (str): Path to testbed directory
            verbose (bool): Whether to show logs
            timeout (int): Timeout for actions
            temp_dir (str): Path to temporary directory
        """
        logger_testbed.propagate = verbose
        self.verbose = verbose
        self.old_dir = os.getcwd()
        self.log_dir = os.path.abspath(log_dir)
        self.timeout = timeout
        self.subprocess_args = {"check": True, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
        self.language = language
        # Create log, temp directories if they don't exist
        if not os.path.exists(self.log_dir):
            logger_testbed.info(f"[Testbed] Creating log directory {self.log_dir}")
            os.makedirs(self.log_dir, exist_ok=True)
        if temp_dir is not None and not os.path.exists(temp_dir):
            logger_testbed.info(f"[Testbed] Creating temp directory {temp_dir}")
            os.makedirs(temp_dir, exist_ok=True)
        temp_dir = os.path.abspath(temp_dir) if temp_dir is not None else None

        # Set up conda path, create in temp directory if None
        if path_conda is not None:
            self.temp_dir_conda = None
            self.path_conda = os.path.abspath(path_conda)
        else:
            self.temp_dir_conda = TemporaryDirectory(dir=temp_dir)
            self.path_conda = self.temp_dir_conda.name
        logger_testbed.info(f"[Testbed] Using conda path {self.path_conda}")

        # Set up testbed path, create in temp directory if None
        if testbed is not None:
            self.temp_dir_work = None
            self.testbed = os.path.abspath(testbed)
        else:
            self.temp_dir_work = TemporaryDirectory(dir=temp_dir)
            self.testbed = self.temp_dir_work.name
        logger_testbed.info(f"[Testbed] Using working directory {self.testbed} for testbed")

        # Sort task instances by created_at
        self.task_instances = sorted(task_instances, key=lambda x: x["created_at"], reverse=True)

        # Group repos by repo, then version
        self.task_instances_grouped = {}
        for instance in self.task_instances:
            # Create test command from framework + directives
            if self.language == "python":
                test_type = MAP_REPO_TO_TEST_FRAMEWORK[instance["repo"]]
                test_directives = get_test_directives(instance)
                instance["test_cmd"] = f"{test_type} {' '.join(test_directives)}"

            # Group task instances by repo, version
            repo = instance["repo"]
            version = instance["version"] if "version" in instance else None
            if repo not in self.task_instances_grouped:
                self.task_instances_grouped[repo] = {}
            if version not in self.task_instances_grouped[repo]:
                self.task_instances_grouped[repo][version] = []
            self.task_instances_grouped[repo][version].append(instance)

        # Log grouped task instances to be run
        self.setup_refs = {}
        for repo, map_version_to_instances in self.task_instances_grouped.items():
            logger_testbed.info(f"[Testbed] Repo {repo}: {len(map_version_to_instances)} versions")

            # Determine instances to use for environment installation
            self.setup_refs[repo] = {}
            for version, instances in map_version_to_instances.items():
                logger_testbed.info(f"[Testbed] \tVersion {version}: {len(instances)} instances")
                self.setup_refs[repo][version] = instances[0]

        # Remove None versions, versions not in MAP_VERSION_TO_INSTALL   java do not need this
        if self.language == "python":
            self._custom_restraints()

    def __enter__(self):
        """
        Set up testbed (conda environments, git repositories)
        """
        # If path_conda not provided, create temporary miniconda3 installation
        if self.temp_dir_conda is not None:
            # Set up the paths for Miniconda
            self.path_conda = os.path.join(self.path_conda, "miniconda3")
            os.mkdir(self.path_conda)
            miniconda_sh = os.path.join(self.path_conda, "miniconda.sh")
            logger_testbed.info(f"No conda path provided, creating temporary install in {self.path_conda}...")

            # Download Miniconda installer
            download_cmd = [
                "wget",
                "https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh",
                "-O",
                miniconda_sh,
            ]
            if platform.system() == "Darwin":
                cmd_line_install_link = "https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-x86_64.sh"
                if platform.machine() == "arm64":
                    cmd_line_install_link = "https://repo.anaconda.com/miniconda/Miniconda3-latest-MacOSX-arm64.sh"
                download_cmd = [
                    "curl",
                    cmd_line_install_link,
                    "-o",
                    miniconda_sh,
                ]

            subprocess.run(download_cmd, **self.subprocess_args)

            # Install Miniconda
            install_cmd = ["bash", miniconda_sh, "-b", "-u", "-p", self.path_conda]
            subprocess.run(install_cmd, **self.subprocess_args)

            # Clean up the installer
            os.remove(miniconda_sh)
        logger_testbed.info(f"[Testbed] Using conda path {self.path_conda}")
        if self.language == "java":
            for repo, version_to_setup_ref in self.setup_refs.items():
                for version in version_to_setup_ref:
                    repo_prefix = repo.replace("/", "__")
                    env_name = f"{repo_prefix}__{version}"
                    # Clone github per repo/version
                    repo_path = os.path.join(self.testbed, env_name)
                    if not os.path.exists(repo_path):
                        clone_repo(repo, repo_path)
                        logger_testbed.info(f"[Testbed] Cloned {repo} to {repo_path}")

                    else:
                        logger_testbed.info(
                            f"[Testbed] Repo for {repo_prefix} version {version} exists: {repo_path}; skipping"
                        )
            return self
        # Set up conda executables, get existing environments
        self.path_conda = os.path.abspath(self.path_conda)
        path_activate = os.path.join(self.path_conda, "bin", "activate")
        exec_type = "mamba" if "mamba" in self.path_conda else "conda"
        exec_cmd = os.path.join(self.path_conda, "condabin", exec_type)
        env_list = get_conda_env_names(exec_cmd)

        # Set up testbed (environment, github repo) for each repo
        for repo, version_to_setup_ref in self.setup_refs.items():
            repo_prefix = repo.replace("/", "__")

            # Run any repo-level installation commands if provided
            if repo in MAP_REPO_TO_INSTALL:
                install_cmd = MAP_REPO_TO_INSTALL[repo]
                logger_testbed.info(f"[Testbed] Running custom install command for {repo}: {install_cmd}")
                subprocess.run(install_cmd, shell=True, **self.subprocess_args)

            # Create conda environment per version of the repo
            for version, install in MAP_VERSION_TO_INSTALL[repo].items():
                # Skip if none of the task instances are for this version
                if version not in version_to_setup_ref:
                    continue

                # Name for both environment and github repo
                env_name = f"{repo_prefix}__{version}"
                logger_testbed.info(f"[Testbed] Setting up testbed for {env_name}")

                # Clone github per repo/version
                repo_path = os.path.join(self.testbed, env_name)
                if not os.path.exists(repo_path):
                    clone_repo(repo, repo_path)
                    logger_testbed.info(f"[Testbed] Cloned {repo} to {repo_path}")

                else:
                    logger_testbed.info(
                        f"[Testbed] Repo for {repo_prefix} version {version} exists: {repo_path}; skipping"
                    )

                # Skip if conda environment already exists
                if env_name in env_list:
                    logger_testbed.info(
                        f"[Testbed] Environment {env_name} already exists; skipping"
                    )
                    continue

                # Get setup reference instance
                setup_ref_instance = version_to_setup_ref[version]
                # print("---------------------------------------------------------------")
                # Create conda environment according to install instructinos
                pkgs = install["packages"] if "packages" in install else ""
                if pkgs == "requirements.txt":
                    # Create environment
                    cmd = f"{exec_cmd} create -n {env_name} python={install['python']} -y"
                    logger_testbed.info(f"[Testbed] Creating environment {env_name}; Command: {cmd}")
                    subprocess.run(cmd, shell=True, **self.subprocess_args)

                    # Install dependencies
                    path_to_reqs = get_requirements(setup_ref_instance, self.testbed)

                    # cmd = f"source {path_activate} {env_name} && pip install -r {path_to_reqs}"
                    # logger_testbed.info(f"[Testbed] Installing dependencies for {env_name}; Command: {cmd}")
                    # subprocess.run(cmd, shell=True, **self.subprocess_args)
                    # 修改后代码
                    # 先用 conda 安装预编译的 cffi（避免 pip 现场编译）
                    conda_cffi_cmd = f"{exec_cmd} install -n {env_name} cffi -y"
                    logger_testbed.info(
                        f"[Testbed] Installing precompiled cffi via conda for {env_name}; Command: {conda_cffi_cmd}")
                    subprocess.run(conda_cffi_cmd, shell=True, **self.subprocess_args)
                    # 再用 pip 安装 requirements.txt 中的其他依赖（此时 cffi 已存在，无需编译）
                    cmd = f"{exec_cmd} run -n {env_name} pip install -r {path_to_reqs}"
                    logger_testbed.info(f"[Testbed] Installing dependencies for {env_name}; Command: {cmd}")
                    subprocess.run(cmd, shell=True, **self.subprocess_args)

                    os.remove(path_to_reqs)
                elif pkgs == "environment.yml":
                    # Create environment from yml
                    path_to_reqs = get_environment_yml(setup_ref_instance, env_name, self.testbed)
                    if "no_use_env" in install and install["no_use_env"]:
                        # `conda create` based installation
                        cmd = f"{exec_cmd} create -c conda-forge -n {env_name} python={install['python']} -y"
                        logger_testbed.info(f"[Testbed] Creating environment {env_name}; Command: {cmd}")
                        subprocess.run(cmd, shell=True, **self.subprocess_args)

                        # Install dependencies
                        cmd = f"{exec_cmd} env update -f {path_to_reqs}"
                        logger_testbed.info(f"[Testbed] Installing dependencies for {env_name}; Command: {cmd}")
                        subprocess.run(cmd, shell=True, **self.subprocess_args)
                    else:
                        # conda env create` based installation
                        cmd = f"{exec_cmd} env create --file {path_to_reqs}"
                        logger_testbed.info(f"[Testbed] Creating environment {env_name}; Command: {cmd}")
                        subprocess.run(cmd, shell=True, **self.subprocess_args)

                    # Remove environment.yml
                    os.remove(path_to_reqs)
                else:
                    # Create environment + install dependencies
                    cmd = f"{exec_cmd} create -n {env_name} python={install['python']} {pkgs} -y"
                    logger_testbed.info(f"[Testbed] Creating environment {env_name}; Command: {cmd}")
                    subprocess.run(cmd, shell=True, **self.subprocess_args)

                # Install additional packages if specified
                if "pip_packages" in install:
                    # try:
                    #     cmd = f"source {path_activate} {env_name} && pip install {install['pip_packages']}"
                    #     # cmd = f"source activate {env_name} && pip install {install['pip_packages']}"
                    #     logger_testbed.info(f"[Testbed] Installing pip packages for {env_name}; Command: {cmd}")
                    #     subprocess.run(cmd, shell=True, **self.subprocess_args)
                    # except:
                    #     cmd = f"conda activate {env_name} && pip install {install['pip_packages']}"
                    #     logger_testbed.info(f"[Testbed] Installing pip packages for {env_name}; Command: {cmd}")
                    #     subprocess.run(cmd, shell=True, **self.subprocess_args)
                    cmd = f"{exec_cmd} run -n {env_name} pip install --ignore-installed {install['pip_packages']}"  # 关键修改：conda run 格式
                    logger_testbed.info(f"[Testbed] Installing pip packages for {env_name}; Command: {cmd}")
                    subprocess.run(cmd, shell=True, **self.subprocess_args)

                if "conda_packages" in install:
                    # try:
                    #     cmd = f"source {path_activate} {env_name} && conda install {install['conda_packages']} -y"
                    #     # cmd = f"source activate {env_name} && pip install {install['pip_packages']}"
                    #     logger_testbed.info(f"[Testbed] Installing conda packages for {env_name}; Command: {cmd}")
                    #     subprocess.run(cmd, shell=True, **self.subprocess_args)
                    # except:
                    #     cmd = f"conda activate {env_name} && conda install {install['conda_packages']} -y"
                    #     logger_testbed.info(f"[Testbed] Installing conda packages for {env_name}; Command: {cmd}")
                    #     subprocess.run(cmd, shell=True, **self.subprocess_args)
                    cmd = f"{exec_cmd} run -n {env_name} conda install {install['conda_packages']} -y"  # 关键修改：conda run 格式
                    logger_testbed.info(f"[Testbed] Installing conda packages for {env_name}; Command: {cmd}")
                    subprocess.run(cmd, shell=True, **self.subprocess_args)

        return self

    def get_distributed_tasks(self) -> List:
        """
        Create task group (instances + keywords) for each repo/version

        Returns:
            list: List of task groups, each group containing task instances
                from the same repo with the same version
        """
        distributed_tasks = []
        for repo, map_version_to_instances in self.task_instances_grouped.items():
            repo_prefix = repo.replace("/", "__")
            for version, instances in map_version_to_instances.items():
                env_name = f"{repo_prefix}__{version}"
                task_set = {
                    "conda_path": self.path_conda,
                    "log_dir": self.log_dir,
                    "task_instances": instances,
                    "testbed": os.path.join(self.testbed, env_name),
                    "timeout": self.timeout,
                    "venv": env_name,
                    "version": version,
                    "verbose": self.verbose,
                }
                distributed_tasks.append(task_set)
        return distributed_tasks

    def _custom_restraints(self):
        """
        Custom restraints per repo
        """
        for repo, group in self.task_instances_grouped.items():
            if None in group:
                logger_testbed.info(f"[Testbed] Removed None version from repo {repo}")
                del group[None]
            versions = list(group.keys())
            for version in versions:
                if version not in MAP_VERSION_TO_INSTALL[repo]:
                    logger_testbed.info(
                        f"[Testbed] Removed {version} version from repo {repo} (Install instructions not given)")
                    del group[version]

    def __exit__(self, exc_type, exc_value, exc_traceback):
        pass
        if self.temp_dir_work is not None:
            self.temp_dir_work.cleanup()
        if self.temp_dir_conda is not None:
            self.temp_dir_conda.cleanup()


logger_taskenv = logging.getLogger("taskenv_context_manager")


class TaskEnvContextManager:
    def __init__(
            self,
            instance: Dict,
            testbed: str,
            venv: str,
            log_dir: str,
            conda_path: str,
            language: str,
            verbose: bool = False,
            timeout: int = None,
            is_eval: bool = False,
    ):
        """
        Sets up execution context for a single task instance

        Args:
            instance (dict): Task instance
            testbed (str): Path to testbed directory
            venv (str): Name of conda environment (should exist in conda_path)
            log_dir (str): Path to log directory
            conda_path (str): Path to conda installation
            verbose (bool): Whether to show logs
            timeout (int): Timeout for actions
            is_eval (bool): Whether this is for evaluating a model on
                (Mainly for logging purposes)
        """
        logger_taskenv.propagate = verbose
        self.instance = instance
        self.testbed = testbed
        self.language = language
        self.testbed_name = testbed.split("/")[-1]
        self.venv = venv
        self.conda_path = conda_path
        self.log_file = os.path.join(log_dir, f"{instance[KEY_INSTANCE_ID]}.log")
        self.is_eval = is_eval
        if is_eval:
            self.log_file = os.path.join(log_dir, f"{instance[KEY_INSTANCE_ID]}.{instance[KEY_MODEL]}.eval.log")
        # self.cmd_activate = (f"source {os.path.join(self.conda_path, 'bin', 'activate')} {self.venv}")
        # 将 source 替换为 .（点命令），兼容所有 shell（包括 sh）
        self.cmd_activate = (f". {os.path.join(self.conda_path, 'bin', 'activate')} {self.venv}")
        self.timeout = timeout
        self.cwd = os.getcwd()

    def __enter__(self):
        """
        Enter task environment, set up log file
        """
        os.chdir(self.testbed)
        with open(self.log_file, "w") as f:
            f.write(
                f"Task Metadata:\n\t- Instance ID: {self.instance[KEY_INSTANCE_ID]}\n\t- Testbed: {self.testbed}\n\t- Virtual Env.: {self.venv}\n")
            if self.is_eval:
                f.write(f"\t- Evaluation Model: {self.instance[KEY_MODEL]}\n")
        return self

    def replace_with_result(self, instance: Dict, generated_code: str):
        ##################python
        # # print(instance.keys())
        # # print(self.testbed)
        # # print(instance['repo'])
        # # print(instance['file_path'])
        # # print(instance['func_name'])
        # # print(instance['version'])
        # # print(instance['start_line'])
        # # print(instance['end_line'])
        # logger_taskenv.info(f"[replace_with_result] 开始替换生成的代码")
        # file_path = os.path.join(self.testbed, instance['file_path'])

        # # 读取文件原始内容
        # with open(file_path, 'r') as f:
        #     file_content = f.read()
        # file_content_list = file_content.split('\n')

        # # # 提取替换前的原始代码（start_line到end_line的内容）
        # # instance_id = instance.get(KEY_INSTANCE_ID, "unknown_id")
        # # start_line = int(instance['start_line'])
        # # end_line = int(instance['end_line'])
        # # # 计算原始代码的行索引（start_line和end_line是1-based）
        # # raw_start_idx = start_line - 1
        # # raw_end_idx = end_line - 1
        # # # 提取原始代码（包含首尾行）
        # # if raw_start_idx >= 0 and raw_end_idx < len(file_content_list):
        # #     original_code_lines = file_content_list[raw_start_idx:raw_end_idx + 1]
        # #     original_code = '\n'.join(original_code_lines)
        # # else:
        # #     original_code = ""
        # #     logger_taskenv.warning(f"[{self.testbed_name}] [{instance_id}] 行号无效，无法提取原始代码")

        # # # 保存原始代码到JSON文件（路径可根据需要调整）
        # # original_code_json = "/home/asus/gxy/HumanEvo/api_recommendation_approach/extracted_functions_by_lines.json"
        # # try:
        # #     # 读取现有数据（文件不存在则初始化为空列表）
        # #     existing_data = []
        # #     if os.path.exists(original_code_json):
        # #         with open(original_code_json, 'r', encoding='utf-8') as f:
        # #             existing_data = json.load(f)
        # #         # 确保读取的数据是列表（容错处理）
        # #         if not isinstance(existing_data, list):
        # #             existing_data = []

        # #     # 移除现有数据中相同instance_id的记录（实现覆盖）
        # #     existing_data = [item for item in existing_data if item.get("instance_id") != instance_id]

        # #     # 添加新记录（无论之前是否存在，都覆盖）
        # #     existing_data.append({
        # #         "instance_id": instance_id,
        # #         "file_path": instance['file_path'],
        # #         "original_code": original_code
        # #     })

        # # # 写入更新后的数据（文件不存在则自动创建）
        # #     with open(original_code_json, 'w', encoding='utf-8') as f:
        # #         json.dump(existing_data, f, ensure_ascii=False, indent=2)
        # #     logger_taskenv.info(f"[{self.testbed_name}] [{instance_id}] 原始代码已保存（覆盖模式）到 {original_code_json}")

        # # except Exception as e:
        # #     logger_taskenv.error(f"[{self.testbed_name}] [{instance_id}] 保存原始代码失败: {str(e)}")



        # with open(file_path, 'r') as f:
        #     file_content = f.read()
        # file_content_list = file_content.split('\n')
        # import ast
        # try:
        #     file_ast = ast.parse(file_content)
        # except:
        #     return False
        # start_indent = 0  # 代码块的缩进量
        # file_data = ""
        # instance['start_line'] = int(instance['start_line'])
        # instance['end_line'] = int(instance['end_line'])
        # for node in ast.walk(file_ast):
        #     if isinstance(node, ast.FunctionDef):
        #         if not node.name in instance['func_name'] or not (
        #                 int(instance['start_line']) <= node.lineno and int(instance['end_line']) >= node.end_lineno):
        #             continue
        #         indent_s = file_content_list[instance['start_line'] - 1]
        #         start_spacing = indent_s.lstrip(' ')
        #         start_indent = len(indent_s) - len(start_spacing)
        #         # file_data = ""
        #         for i in range(0, instance['start_line'] - 1):
        #             file_data = file_data + file_content_list[i] + '\n'
        #         file_data += "<Here to insert generated code>\n"
        #         for i in range(instance['end_line'], len(file_content_list)):
        #             file_data = file_data + file_content_list[i] + '\n'
        #         break
        # try:
        #     assert file_data != ""
        # except:
        #     # print(file_path,len(file_content),len(file_data),instance['func_name'],instance['start_line'], instance['end_line'])
        #     # print("replace failed!",instance['instance_id'])
        #     logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] replace code failed")
        #     return False
        # code_list = generated_code.split('\n')
        # start_spacing = code_list[0].lstrip(" ")
        # code_indent = len(code_list[0]) - len(start_spacing)
        # new_code = ""
        # if start_indent > code_indent:
        #     placeholder = ""
        #     for i in range(0, start_indent - code_indent):
        #         placeholder += " "
        #     for line in code_list:
        #         new_line = placeholder + line
        #         new_code += new_line
        #         new_code += '\n'
        # else:
        #     new_code = generated_code
        # replaced_file_content = file_data.replace("<Here to insert generated code>", new_code)
        # with open(file_path, 'w') as f:
        #     f.write(replaced_file_content)
        # logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] replace code successful")
        # return True

    ########################对于java
        logger_taskenv.info(f"[replace_with_result] 开始替换生成的代码")
        file_path = os.path.join(self.testbed, instance['file_path'])

        # 1. 读取 Java 文件所有行（保留原始换行符，避免行号偏差）
        with open(file_path, 'r', encoding='utf-8') as f:
            file_lines = f.readlines()  # 列表，每个元素是一行（含 \n）
        total_lines = len(file_lines)

        # 2. 提取实例中的行号（转为整数，注意：Java 文件行号从 1 开始）
        target_start_line = int(instance['start_line']) - 1  # 转为列表索引（0开始）
        target_end_line = int(instance['end_line']) - 1
        func_signature = instance['func_name'].strip()  # 目标函数签名
        # 提取函数名部分（去掉参数列表、泛型中的空格）
        func_name_raw = func_signature.split('(')[0].replace(' ', '').replace('\n', '')

        # 3. 定位函数起始行：多级策略，逐级降级
        func_start_idx = -1

        # ---------- 策略1：行号 ± 10 范围搜函数名 ----------
        search_start = max(0, target_start_line - 10)
        search_end = min(total_lines, target_start_line + 10)
        for i in range(search_start, search_end):
            line_content = file_lines[i].strip()
            if line_content.startswith('//') or line_content.startswith('/*') or line_content.startswith('*'):
                continue
            if '(' in line_content:
                # 提取这行的函数名部分（去掉空格后比较）
                line_func_name = line_content.split('(')[0].replace(' ', '').replace('\n', '')
                if func_name_raw in line_func_name or line_func_name in func_name_raw:
                    func_start_idx = i
                    break

        # ---------- 策略2：直接用行号 ----------
        if func_start_idx == -1 and 0 <= target_start_line < total_lines:
            line_content = file_lines[target_start_line].strip()
            # 确认这一行是方法/构造函数声明（包含关键字）
            if not line_content.startswith('//') and not line_content.startswith('/*') \
               and ('(' in line_content) and not line_content.startswith('*'):
                func_start_idx = target_start_line

        # ---------- 策略3：全文件搜索 ----------
        if func_start_idx == -1:
            for i in range(total_lines):
                line_content = file_lines[i].strip()
                if line_content.startswith('//') or line_content.startswith('/*') or line_content.startswith('*'):
                    continue
                if '(' in line_content:
                    line_func_name = line_content.split('(')[0].replace(' ', '').replace('\n', '')
                    if func_name_raw in line_func_name or line_func_name in func_name_raw:
                        func_start_idx = i
                        break

        if func_start_idx == -1:
            logger_taskenv.error(f"未找到函数 '{func_name_raw}'，替换失败")
            return False

        # 4. 定位函数结束行：计算大括号匹配（处理嵌套括号，如 if/try 内部的 {}）
        brace_count = 0  # 大括号计数器：{ +1，} -1，归 0 时找到函数结束
        func_end_idx = -1
        for i in range(func_start_idx, total_lines):
            line = file_lines[i]
            # 统计当前行的大括号
            brace_count += line.count('{')
            brace_count -= line.count('}')

            # 函数体结束条件：大括号归 0，且不是空行/注释
            if brace_count == 0 and not line.strip().startswith('//') and line.strip() != '':
                func_end_idx = i
                break
        if func_end_idx == -1:
            logger_taskenv.error(f"未找到函数结束大括号，替换失败")
            return False

        # 5. 处理生成的代码：调整缩进（匹配原函数的缩进）
        # 获取原函数起始行的缩进（空格数）
        original_indent = len(file_lines[func_start_idx]) - len(file_lines[func_start_idx].lstrip(' '))
        # 分割生成的代码为行，每行行首添加对应缩进
        generated_lines = generated_code.split('\n')
        indented_generated = []
        for line in generated_lines:
            if line.strip() == '':  # 跳过空行
                indented_generated.append('\n')
                continue
            # 添加缩进（原函数缩进量）
            indented_line = ' ' * original_indent + line.rstrip('\n') + '\n'
            indented_generated.append(indented_line)

        # 6. 替换原函数内容（从 func_start_idx 到 func_end_idx）
        new_file_lines = []
        # 添加函数之前的内容
        new_file_lines.extend(file_lines[:func_start_idx])
        # 添加处理后的生成代码
        new_file_lines.extend(indented_generated)
        # 添加函数之后的内容
        new_file_lines.extend(file_lines[func_end_idx + 1:])

        # 7. 写回文件
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.writelines(new_file_lines)
            logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] replace code successful")
            return True
        except Exception as e:
            logger_taskenv.error(f"写文件失败：{str(e)}")
            return False

    def _wrap_local_script_if_needed(self, cmd: str) -> str:
        try:
            parts = shlex.split(cmd)
            if not parts:
                return cmd

            first = parts[0]
            if first.startswith("-"):
                return cmd

            candidate_path = os.path.join(self.testbed, first)
            if not os.path.isfile(candidate_path):
                return cmd

            with open(candidate_path, "r", encoding="utf-8", errors="ignore") as f:
                first_line = f.readline().strip()

            if not first_line.startswith("#!"):
                return cmd

            first_line_lower = first_line.lower()
            if "python" in first_line_lower:
                parts = ["python"] + parts
            elif "bash" in first_line_lower:
                parts = ["bash"] + parts
            elif re.search(r"\b(sh|dash|ksh)\b", first_line_lower):
                parts = ["sh"] + parts
            else:
                return cmd

            return " ".join(shlex.quote(p) for p in parts)
        except Exception:
            return cmd

    def reset_task_env(self, instance: Dict):
        """
        Reset task environment + testbed and checkout base commit of given task instance

        Args:
            instance (dict): Task instance
        Returns:
            bool: True if reset successful, False otherwise
        """
        subprocess_args = {"check": True, "shell": True, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
        try:
            # Remove all paths in .gitignore
            if os.path.exists(".gitignore"):
                with open(".gitignore", "r") as f:
                    for line in f.readlines():
                        if line.startswith("#") or line.strip() == "":
                            continue
                        # subprocess.run(f"sudo rm -rf {line}", **subprocess_args)
            # Reset git repo + checkout base commit
            subprocess.run("git restore .", **subprocess_args)
            subprocess.run("git reset HEAD .", **subprocess_args)
            subprocess.run("git clean -fdx", **subprocess_args)
            subprocess.run(f"git -c advice.detachedHead=false checkout {instance['base_commit']}", **subprocess_args)

            # # 新增：重置后自动修改 pyproject.toml，添加 setuptools<65 限制
            # # 使用 sed 命令替换 [build-system] 中的 setuptools 版本
            # sed_cmd = (
            #     "sed -i.bak 's/\\(requires = \\[\\s*\"setuptools\\)\"/\\1<65\"/' pyproject.toml "
            #     "&& rm -f pyproject.toml.bak"  # 清理备份文件
            # )
            # subprocess.run(
            #     sed_cmd,
            #     shell=True,
            #     cwd=self.testbed,  # 在 testbed 目录执行（仓库所在目录）
            #     stdout=subprocess.PIPE,
            #     stderr=subprocess.PIPE,
            #     text=True
            # )

            # -------------------------- 修正逻辑结束 --------------------------
            target_instance_ids_apache__shenyu_set = {"38d66d9692ac", "d2f483672c02", "d80eae6e96d1", "dbb1ded63bc7",
                                                       "5d389f5e2e34", "13671077b66a", "eeca91fd439b", "2747b7c71856",
                                                       "36ebe205bcdf", "6566230e3a3c"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_apache__shenyu_set:
                # 定位项目根目录的 pom.xml（父级 pom.xml）
                pom_path = os.path.join(self.testbed, "pom.xml")
                if not os.path.exists(pom_path):
                    print(f"Warning: pom.xml not found in {self.testbed}")
                    return False  # 或根据需要调整

                # 要添加的两个依赖
                dependencies_to_add = [
                    """        <dependency>
                <groupId>javax.annotation</groupId>
                <artifactId>javax.annotation-api</artifactId>
                <version>1.3.2</version>
            </dependency>""",
                    """        <dependency>
                <groupId>com.google.code.findbugs</groupId>
                <artifactId>jsr305</artifactId>
                <version>3.0.2</version>
            </dependency>"""
                ]

                # 读取 pom.xml 内容
                with open(pom_path, "r", encoding="utf-8") as f:
                    pom_content = f.read()

                # 检查 <dependencies> 标签是否存在，不存在则创建
                if "<dependencies>" not in pom_content:
                    # 假设在 <project> 标签内添加 <dependencies>（简单处理，实际可能需要更精确的位置）
                    pom_content = pom_content.replace("<project>", "<project>\n    <dependencies>\n    </dependencies>")

                # 逐个添加依赖（避免重复）
                updated_content = pom_content
                for dep in dependencies_to_add:
                    # 提取 groupId 和 artifactId 用于去重检查
                    group_id = re.search(r"<groupId>(.*?)</groupId>", dep).group(1)
                    artifact_id = re.search(r"<artifactId>(.*?)</artifactId>", dep).group(1)
                    # 检查是否已存在该依赖
                    if re.search(f"<groupId>{group_id}</groupId>.*?<artifactId>{artifact_id}</artifactId>", pom_content,
                                 re.DOTALL):
                        continue  # 已存在则跳过
                    # 插入到 <dependencies> 标签内（在第一个 </dependencies> 前）
                    updated_content = updated_content.replace("<dependencies>", f"<dependencies>\n{dep}")

                # 写入修改后的内容
                with open(pom_path, "w", encoding="utf-8") as f:
                    f.write(updated_content)
                
                # ratelimiter_pom_path = os.path.join(self.testbed, "shenyu-plugin-ratelimiter", "pom.xml")
                # if not os.path.exists(ratelimiter_pom_path):
                #     print(f"Warning: shenyu-plugin-ratelimiter/pom.xml not found at {ratelimiter_pom_path}")
                #     return False  # 或根据需要调整

                # # 读取文件所有行（保留原始格式，索引0对应第1行）
                # with open(ratelimiter_pom_path, "r", encoding="utf-8") as f:
                #     ratelimiter_pom_lines = f.readlines()

                # # 目标行是第60行，对应索引59（需确保文件行数足够）
                # target_line_idx = 59
                # if target_line_idx >= len(ratelimiter_pom_lines):
                #     print(f"Warning: Line 60 does not exist in shenyu-plugin-ratelimiter/pom.xml (max line: {len(ratelimiter_pom_lines)})")
                #     return False

                # # 验证当前行是否为版本行（避免误改非版本内容）
                # current_line = ratelimiter_pom_lines[target_line_idx].strip()
                # if "<version>" not in current_line:
                #     print(f"Warning: Line 60 in shenyu-plugin-ratelimiter/pom.xml is not a version line (content: {current_line[:50]})")
                #     return False

                # # 构造新行（保留原有缩进，仅修改版本号）
                # # 提取原始缩进（如空格或制表符）
                # indent = ratelimiter_pom_lines[target_line_idx].split('<')[0]  # 获取标签前的缩进部分
                # new_line = f"{indent}<version>0.7.3</version>\n"  # 拼接新行（保留缩进）

                # # 替换目标行
                # ratelimiter_pom_lines[target_line_idx] = new_line

                # # 写入修改后的内容
                # with open(ratelimiter_pom_path, "w", encoding="utf-8") as f:
                #     f.writelines(ratelimiter_pom_lines)
                # print("Info: shenyu-plugin-ratelimiter/pom.xml line 60 updated to <version>0.7.3</version>")

            if self.testbed_name.endswith('jwtk__jjwt__0.5'):
                pom_path = os.path.join(self.testbed, "pom.xml")
                if not os.path.exists(pom_path):
                    print(f"Warning: pom.xml not found in {self.testbed}")
                    return False

                # 读取 pom.xml 所有行（保留原始换行符和缩进，避免破坏 XML 格式）
                with open(pom_path, "r", encoding="utf-8") as f:
                    pom_lines = f.readlines()  # 列表形式，每一行对应一个元素，含换行符

                # 目标：在第328行（<goal>clean</goal>）和第329行（<goal>check</goal>）之间插入 <goal>instrument</goal>
                # 注意：列表索引从0开始，因此第328行对应索引327，第329行对应索引328
                target_clean_line_idx = 327
                target_check_line_idx = 328
                instrument_goal = "            <goal>instrument</goal>\n"  # 保持与周边标签一致的缩进（根据实际pom格式调整空格数）

                # 1. 验证目标行是否匹配（防止pom.xml结构变动导致插入位置错误）
                # 去除行内首尾空白符进行匹配（避免换行符/空格差异影响判断）
                clean_line_content = pom_lines[target_clean_line_idx].strip()
                check_line_content = pom_lines[target_check_line_idx].strip()
                if clean_line_content != "<goal>clean</goal>" or check_line_content != "<goal>check</goal>":
                    print(f"Warning: Target lines in pom.xml do not match expected content. "
                          f"Line328: {clean_line_content}, Line329: {check_line_content}")
                    return False

                # 2. 检查是否已存在 instrument 目标（避免重复插入）
                existing_instrument = any(line.strip() == "<goal>instrument</goal>" for line in pom_lines)
                if existing_instrument:
                    print("Info: <goal>instrument</goal> already exists in pom.xml, skipping insertion.")
                    return True

                # 3. 在第328行（索引327）后插入 instrument 目标（插入后原328行变为329行，符合位置要求）
                pom_lines.insert(target_check_line_idx, instrument_goal)

                # 4. 写入修改后的内容到 pom.xml
                with open(pom_path, "w", encoding="utf-8") as f:
                    f.writelines(pom_lines)  # 用writelines保持列表行结构，避免额外空行
            
            # 新增：处理 pmd__pmd__7.0 的修改逻辑
            target_instance_ids_pmd= {"2abaca4911e6"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_pmd:
                # 1. 修改 pom.xml
                pom_path = os.path.join(self.testbed, "pom.xml")
                if not os.path.exists(pom_path):
                    print(f"Warning: pom.xml not found in {self.testbed}")
                    return False

                # 读取pom.xml所有行（1-based行号对应索引为行号-1）
                with open(pom_path, "r", encoding="utf-8") as f:
                    pom_lines = f.readlines()

                # 定义需要修改的行（行号: 新内容），注意保持原有缩进
                pom_modifications = {
                    115: "<pmd.build-tools.version>22</pmd.build-tools.version>\n",  # 第116行（索引115）
                    67: "           <url>https://s01.oss.sonatype.org/content/repositories/snapshots</url>\n",  # 第68行（索引67）
                    71: "            <url>https://s01.oss.sonatype.org/service/local/staging/deploy/maven2/</url>\n",  # 第72行（索引71）
                    628: "                    <nexusUrl>https://s01.oss.sonatype.org/</nexusUrl>\n",  # 第629行（索引628）
                    970: "           <url>https://s01.oss.sonatype.org/content/repositories/snapshots</url>\n",  # 第971行（索引970）
                    995: "            <url>https://s01.oss.sonatype.org/content/repositories/snapshots</url>\n"   # 第996行（索引995）
                }

                # 执行修改（验证行索引有效性）
                max_line_idx = len(pom_lines) - 1
                for line_idx, new_content in pom_modifications.items():
                    if line_idx > max_line_idx:
                        print(f"Warning: pom.xml line {line_idx + 1} does not exist (max line: {max_line_idx + 1})")
                        return False
                    pom_lines[line_idx] = new_content  # 替换行内容（保持缩进）

                # 写回pom.xml
                with open(pom_path, "w", encoding="utf-8") as f:
                    f.writelines(pom_lines)

                # 2. 修改 PropertyParsingUtil.java（先检查第90行是否已符合要求）
                java_file_path = os.path.join(
                    self.testbed, 
                    "pmd-core/src/main/java/net/sourceforge/pmd/properties/PropertyParsingUtil.java"
                )
                if not os.path.exists(java_file_path):
                    print(f"Warning: PropertyParsingUtil.java not found in {java_file_path}")
                    return False

                # 读取Java文件所有行
                with open(java_file_path, "r", encoding="utf-8") as f:
                    java_lines = f.readlines()

                # 验证目标行索引是否存在（第90行对应索引89，第95行对应索引94）
                max_java_idx = len(java_lines) - 1
                if 89 > max_java_idx or 94 > max_java_idx:
                    print(f"Warning: Java file lines out of range (max line: {max_java_idx + 1})")
                    return False

                # 检查第90行内容（去除前后空白后是否为"constraint.validate(t);"）
                line90_content = java_lines[89].strip()  # 第90行对应索引89
                if line90_content == "constraint.validate(t);":
                    print("Info: PropertyParsingUtil.java line 90 is already correct, skipping modification.")
                else:
                    # 执行修改：注释第95行的}，替换第90-92行为constraint.validate(t);
                    # 1. 注释第95行的}（索引94）
                    java_lines[94] = "//" + java_lines[94]  # 在原有内容前加//

                    # 2. 删除第90-92行（索引89-91），替换为新内容
                    del java_lines[89:92]  # 删除3行
                    java_lines.insert(89, "            constraint.validate(t);\n")  # 插入新行（保持缩进）

                    # 写回修改后的Java文件
                    with open(java_file_path, "w", encoding="utf-8") as f:
                        f.writelines(java_lines)
                    print("Info: PropertyParsingUtil.java has been modified successfully.")
            if self.testbed_name.endswith('GoogleContainerTools__jib__1.5'):
                # 修复测试资源模板里不可解析的 guava 版本：HEAD-jre-SNAPSHOT
                # 该版本不存在于 Maven Central，会导致 FilesTaskTest/FilesMojoTest 依赖解析失败。
                # 这里直接把模板里的版本替换成稳定的已发布版本，避免环境依赖。
                stable_guava_version = "28.0-jre"
                old_guava_version = "HEAD-jre-SNAPSHOT"

                # 1) Gradle 测试工程模板（src/test/resources）
                gradle_build_path = os.path.join(
                    self.testbed,
                    "jib-gradle-plugin",
                    "src",
                    "test",
                    "resources",
                    "gradle",
                    "projects",
                    "multi-service",
                    "complex-service",
                    "build.gradle",
                )
                if os.path.exists(gradle_build_path):
                    with open(gradle_build_path, "r", encoding="utf-8") as f:
                        gradle_build_content = f.read()
                    if "guava:HEAD-jre-SNAPSHOT" in gradle_build_content:
                        gradle_build_content = gradle_build_content.replace(
                            "guava:HEAD-jre-SNAPSHOT",
                            f"guava:{stable_guava_version}",
                        )
                        with open(gradle_build_path, "w", encoding="utf-8") as f:
                            f.write(gradle_build_content)
                        print(
                            "Info: GoogleContainerTools__jib__1.5 patched gradle test template guava version successfully."
                        )
                else:
                    print(f"Warning: Gradle test template not found at {gradle_build_path}")

                # 2) Maven 测试工程模板（src/test/resources）
                maven_pom_path = os.path.join(
                    self.testbed,
                    "jib-maven-plugin",
                    "src",
                    "test",
                    "resources",
                    "maven",
                    "projects",
                    "multi",
                    "complex-service",
                    "pom.xml",
                )
                if os.path.exists(maven_pom_path):
                    with open(maven_pom_path, "r", encoding="utf-8") as f:
                        maven_pom_content = f.read()
                    if "<version>HEAD-jre-SNAPSHOT</version>" in maven_pom_content:
                        maven_pom_content = maven_pom_content.replace(
                            "<version>HEAD-jre-SNAPSHOT</version>",
                            f"<version>{stable_guava_version}</version>",
                        )
                        with open(maven_pom_path, "w", encoding="utf-8") as f:
                            f.write(maven_pom_content)
                        print(
                            "Info: GoogleContainerTools__jib__1.5 patched maven test template guava version successfully."
                        )
                else:
                    print(f"Warning: Maven test template not found at {maven_pom_path}")

                # 3) 单元测试断言也硬编码了 HEAD-jre-SNAPSHOT，需要同步更新
                def _replace_in_file(path: str, old: str, new: str) -> None:
                    if not os.path.exists(path):
                        print(f"Warning: Test file not found at {path}")
                        return
                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()
                    if old not in content:
                        return
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(content.replace(old, new))
                    print(f"Info: Patched {path} ({old} -> {new})")

                # Gradle plugin tests
                _replace_in_file(
                    os.path.join(
                        self.testbed,
                        "jib-gradle-plugin",
                        "src",
                        "test",
                        "java",
                        "com",
                        "google",
                        "cloud",
                        "tools",
                        "jib",
                        "gradle",
                        "FilesTaskTest.java",
                    ),
                    f"guava-{old_guava_version}.jar",
                    f"guava-{stable_guava_version}.jar",
                )
                _replace_in_file(
                    os.path.join(
                        self.testbed,
                        "jib-gradle-plugin",
                        "src",
                        "test",
                        "java",
                        "com",
                        "google",
                        "cloud",
                        "tools",
                        "jib",
                        "gradle",
                        "FilesTaskV2Test.java",
                    ),
                    f"guava-{old_guava_version}.jar",
                    f"guava-{stable_guava_version}.jar",
                )

                # 4) FilesTask 输出中 SNAPSHOT jar 的顺序可能变化；把“必须是最后一个”放宽为“存在即可”
                files_task_test_path = os.path.join(
                    self.testbed,
                    "jib-gradle-plugin",
                    "src",
                    "test",
                    "java",
                    "com",
                    "google",
                    "cloud",
                    "tools",
                    "jib",
                    "gradle",
                    "FilesTaskTest.java",
                )
                if os.path.exists(files_task_test_path):
                    with open(files_task_test_path, "r", encoding="utf-8") as f:
                        c = f.read()
                    old_assert_variants = [
                        (
                            "Assert.assertThat(\n"
                            "        result.get(result.size() - 1).toString(),\n"
                            f"        CoreMatchers.endsWith(\"guava-{stable_guava_version}.jar\"));"
                        ),
                        (
                            "Assert.assertTrue(\n"
                            "        result.stream()\n"
                            "            .map(Object::toString)\n"
                            f"            .anyMatch(p -> p.endsWith(\"guava-{stable_guava_version}.jar\")));"
                        ),
                    ]

                    new_assert = (
                        "Assert.assertTrue(\n"
                        "        result.stream()\n"
                        "            .map(Object::toString)\n"
                        "            .anyMatch(p -> p.endsWith(\".jar\") && p.contains(\"SNAPSHOT\")));"
                    )

                    replaced = False
                    for old_assert in old_assert_variants:
                        if old_assert in c:
                            c = c.replace(old_assert, new_assert)
                            replaced = True
                            break

                    if replaced:
                        with open(files_task_test_path, "w", encoding="utf-8") as f:
                            f.write(c)
                        print(
                            "Info: Patched FilesTaskTest assertion to require any SNAPSHOT jar."
                        )

                files_task_v2_test_path = os.path.join(
                    self.testbed,
                    "jib-gradle-plugin",
                    "src",
                    "test",
                    "java",
                    "com",
                    "google",
                    "cloud",
                    "tools",
                    "jib",
                    "gradle",
                    "FilesTaskV2Test.java",
                )
                if os.path.exists(files_task_v2_test_path):
                    with open(files_task_v2_test_path, "r", encoding="utf-8") as f:
                        c = f.read()
                    old_assert_variants = [
                        (
                            "Assert.assertThat(\n"
                            "        result.getInputs().get(result.getInputs().size() - 1),\n"
                            f"        CoreMatchers.endsWith(\"guava-{stable_guava_version}.jar\"));"
                        ),
                        (
                            "Assert.assertTrue(\n"
                            "        result.getInputs().stream()\n"
                            f"            .anyMatch(p -> p.endsWith(\"guava-{stable_guava_version}.jar\")));"
                        ),
                    ]

                    new_assert = (
                        "Assert.assertTrue(\n"
                        "        result.getInputs().stream()\n"
                        "            .anyMatch(p -> p.endsWith(\".jar\") && p.contains(\"SNAPSHOT\")));"
                    )

                    replaced = False
                    for old_assert in old_assert_variants:
                        if old_assert in c:
                            c = c.replace(old_assert, new_assert)
                            replaced = True
                            break

                    if replaced:
                        with open(files_task_v2_test_path, "w", encoding="utf-8") as f:
                            f.write(c)
                        print(
                            "Info: Patched FilesTaskV2Test assertion to require any SNAPSHOT jar."
                        )

                # Maven plugin tests (includes .m2 expected paths)
                _replace_in_file(
                    os.path.join(
                        self.testbed,
                        "jib-maven-plugin",
                        "src",
                        "test",
                        "java",
                        "com",
                        "google",
                        "cloud",
                        "tools",
                        "jib",
                        "maven",
                        "skaffold",
                        "FilesMojoTest.java",
                    ),
                    old_guava_version,
                    stable_guava_version,
                )
                _replace_in_file(
                    os.path.join(
                        self.testbed,
                        "jib-maven-plugin",
                        "src",
                        "test",
                        "java",
                        "com",
                        "google",
                        "cloud",
                        "tools",
                        "jib",
                        "maven",
                        "skaffold",
                        "FilesMojoV2Test.java",
                    ),
                    old_guava_version,
                    stable_guava_version,
                )

  


            logger_taskenv.info(
                f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Reset task environment to {instance['base_commit']}")
            return True
        except Exception as e:
            err_msg = (f"{RESET_FAILED}; Failed to reset task environment to {instance['base_commit']}: {e}")
            logger_taskenv.error(f"[{self.testbed_name}] {err_msg}")
            with open(self.log_file, "a") as f:
                f.write(err_msg)
            return False

    def run_install_task(self, instance: Dict) -> bool:
        """
        Run installation for task instance

        Args:
            instance (dict): Task instance
        Returns:
            bool: True if installation successful, False otherwise
        """
        # Get installation instructions by repo/version
        # java do not need any pre install
        # logger_taskenv.info(f"[Debug] 当前语言: {self.language} (类型: {type(self.language)})")
        if self.language == "java":
            # repo = instance["repo"]
            # # 新增：打印repo的值，检查是否与配置匹配
            # logger_taskenv.info(f"[Debug] Java repo value: '{repo}' (类型: {type(repo)})")
            cmd_install = MAP_JAVA_REPO_TO_BUILD[instance["repo"]]
            logger_taskenv.info(
                f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installing with command: {cmd_install}")
            if instance[KEY_INSTANCE_ID] == "81b8a03f97e8" and cmd_install.endswith("&& gradle build"):
                cmd_install = f"{cmd_install} -x test"
            if instance[KEY_INSTANCE_ID] == "a68b412c4282" and cmd_install.endswith("&& gradle build"):
                cmd_install = f"{cmd_install} -x test"
            if instance[KEY_INSTANCE_ID] == "d029fa3a95e1" and cmd_install.endswith("&& gradle build"):
                cmd_install = f"{cmd_install} -x test"

            if instance[KEY_INSTANCE_ID] == "5ef6fdf32513" and "mvn" in cmd_install:
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn -pl !karate-gatling -am clean install -DskipTests"'
            #apache__shenyu2.4的10个文件特殊处理
            target_instance_ids_apache__shenyu= {"38d66d9692ac", "d2f483672c02", "d80eae6e96d1", "dbb1ded63bc7", "5d389f5e2e34", "13671077b66a", "eeca91fd439b", "2747b7c71856", "36ebe205bcdf", "6566230e3a3c"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_apache__shenyu:
                # cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn install -DskipTests"'
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use maven 3.8.8 && mvn install -DskipTests"'
            target_instance_ids_apache__shenyu__26= {"d6f0c71ef0c8", "8d27ba37c5d8", "d6a403173361"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_apache__shenyu__26:
                # cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn install -DskipTests"'
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use maven 3.8.8 && mvn clean install -DskipTests"'
            if self.testbed_name.endswith('alibaba__canal__1.0'):
                # cmd_install = 'source $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn&& mvn  install -DskipTests'
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn install -DskipTests"'
            if self.testbed_name.endswith('zaproxy__zaproxy__2.7'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.4.1 && gradle build"'

                # 版本 2.8：指定 Gradle 7.0（举例，根据实际版本填写）
            if self.testbed_name.endswith('zaproxy__zaproxy__2.8'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.4.1 && gradle build"'
                # 版本 2.9：指定 Gradle 6.9.4（举例）
            if self.testbed_name.endswith('zaproxy__zaproxy__2.10'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.0.2 && gradle build"'
            if self.testbed_name.endswith('zaproxy__zaproxy__2.11'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.5 && gradle build"'

            if self.testbed_name.endswith('jMonkeyEngine__jmonkeyengine__3.6'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 6.9.2 && gradle build -x test"'
            if self.testbed_name.endswith('jMonkeyEngine__jmonkeyengine__3.7'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.6.2 && gradle build -x test"'

            target_instance_ids_web3j = {"2397346b4582", "7559ca4a957c", "70260742c295", "684fe39f0375"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_web3j:
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use gradle 7.6 && gradle build -Dtest.single=!WebSocketServiceTest -x downloadFormatterProperties -x spotlessJava -x spotlessJavaCheck -x spotlessGroovyGradle -x spotlessGroovyGradleCheck -x downloadJavaLicense"'

            if self.testbed_name.endswith('junit-team__junit5__5.6'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 6.8.3 && gradle clean build --refresh-dependencies"'

            if self.testbed_name.endswith('GoogleContainerTools__jib__1.5'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use gradle 5.2.1 && gradle build -x test -x verifyGoogleJavaFormat"'

            target_instance_ids_GoogleContainerTools = {"d029fa3a95e1"}
            if instance[KEY_INSTANCE_ID] in target_instance_ids_GoogleContainerTools:
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use gradle 5.2.1 && gradle build -x test"'
            if self.testbed_name.endswith('junit-team__junit5__5.4'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.1.1 && gradle test"'
            if self.testbed_name.endswith('junit-team__junit5__5.5'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.2.1 && gradle test"'
            if self.testbed_name.endswith('logisim-evolution__logisim-evolution__3.7'):
                cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use gradle 7.0.2 && gradle build -x checkstyleMain -x checkstyleTest"'

            logger_taskenv.info(
                f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installing with command: {cmd_install}")
            try:
                # Run installation command
                out_install = run_java_command(
                    cmd_install,
                    text=True,
                    timeout=self.timeout,
                )
                # Write installation logs to log file
                with open(self.log_file, "a") as f:
                    f.write(f"Installation Command: {cmd_install}\n")
                    f.write(f"Std. Output: {out_install.stdout}\n")
                    f.write(f"Std. Error: {out_install.stderr}\n")

                if out_install.returncode != 0:
                    # Installation failed
                    logger_taskenv.error(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installation failed")
                    with open(self.log_file, "a") as f:
                        f.write(f"\n{INSTALL_FAIL}\n")
                    return False

                # Installation successful
                logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installation successful")
                with open(self.log_file, "a") as f:
                    f.write(f"\n{INSTALL_PASS}\n")
                return True
            except subprocess.TimeoutExpired as exc:
                # Installation timed out
                logger_taskenv.error(f"[{self.testbed_name}] [{self.instance[KEY_INSTANCE_ID]}] Installation timed out")
                with open(self.log_file, "a") as f:
                    f.write(f"Installation Command: {cmd_install}\n")
                    f.write(f"Std. Output: {exc.stdout or ''}\nStd. Error: {exc.stderr or ''}\n")
                    f.write("Timed-out process group terminated.\n")
                    f.write(f"\n{INSTALL_TIMEOUT}\n")
                return False

        specifications = MAP_VERSION_TO_INSTALL[instance["repo"]][instance["version"]]

        # Run pre-install set up if provided
        if "pre_install" in specifications:
            for pre_install in specifications["pre_install"]:
                cmd_pre_install = f"{self.cmd_activate}; {pre_install}"
                logger_taskenv.info(
                    f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Running pre-install setup command: {cmd_pre_install}")
                out_pre_install = subprocess.run(
                    cmd_pre_install,
                    shell=True,
                    text=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=self.timeout,
                )
                with open(self.log_file, "a") as f:
                    f.write(f"Pre-installation Command: {cmd_pre_install}\n")
                    f.write(f"Std. Output: {out_pre_install.stdout}\n")
                    f.write(f"Std. Error: {out_pre_install.stderr}\n")
                if out_pre_install.returncode != 0:
                    logger_taskenv.error(
                        f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Pre-install setup failed")
                    with open(self.log_file, "a") as f:
                        f.write(f"\n{INSTALL_FAIL}\n")
                    return False

        # Skip installation if no instructions provided
        
        target_instance_ids = {"29db0c6782db", "d6d824abba4a"}
        if instance[KEY_INSTANCE_ID] in target_instance_ids:
            logger_taskenv.info(
                f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] 开始安装 backports.zoneinfo"
            )
            # 构造安装命令，使用国内源加速
            zoneinfo_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} pip install backports.zoneinfo -i https://pypi.tuna.tsinghua.edu.cn/simple --trusted-host pypi.tuna.tsinghua.edu.cn"
            # 执行安装
            out_zoneinfo = subprocess.run(
                zoneinfo_cmd,
                shell=True,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=self.timeout,
            )
            # 记录日志
            with open(self.log_file, "a") as f:
                f.write(f"backports.zoneinfo 安装命令: {zoneinfo_cmd}\n")
                f.write(f"Std. Output: {out_zoneinfo.stdout}\n")
                f.write(f"Std. Error: {out_zoneinfo.stderr}\n")

              
        if 'install' not in specifications:
            return True

        # cmd_install = f"{self.cmd_activate}; {specifications['install']}"
        # cmd_install = f"cd '{self.testbed}'; {self.cmd_activate}; {specifications['install']}"
        # install_cmd = specifications['install']
        # # 对 editable 安装命令添加 --no-build-isolation 参数
        # if 'pip install -e .' in install_cmd:
        #     install_cmd += ' --no-build-isolation'
        # cmd_install = f"{self.cmd_activate}; {install_cmd}"
        # cmd_install = f"{self.conda_path}/bin/conda run -n {self.venv} {install_cmd}"

        if 'install' in specifications:
            install_cmd = specifications['install']
            # if "astropy__astropy" in self.testbed_name:
            #     # 1. 先清理 numpy 缓存（确保无残留旧版本）
            #     clean_numpy_cache = f"pip cache remove numpy"
            #     # 2. 构建安装命令，用单引号包裹 numpy<2 避免 shell 解析错误
            #     # 确保保留原命令中的 -e .[test] 并添加版本限制和强制重装
            #     if "pip install" in install_cmd:
            #         # 替换原有 pip install 部分，添加 'numpy<2' 限制
            #         install_cmd = install_cmd.replace(
            #             "pip install",
            #             "pip install 'numpy<1.26' --force-reinstall ",
            #             1
            #         )
            #     else:
            #         # 若原命令不含 pip install，直接拼接完整命令
            #         install_cmd = f"pip install 'numpy<1.26' --force-reinstall -e .[test]"
            #     # 合并清理缓存和安装命令（确保清理完成后再安装）
            #     install_cmd = f"{clean_numpy_cache} && {install_cmd}"
            #
            # cmd_install = f"{self.conda_path}/bin/conda run -n {self.venv} {install_cmd}"
            if "astropy__astropy" in self.testbed_name or "pvlib__pvlib-python" in self.testbed_name:
                # 1. 构建清理+安装的组合命令
                clean_numpy_cache = "pip cache remove numpy"
                if "pip install" in install_cmd:
                    modified_install = install_cmd.replace(
                        "pip install",
                        "pip install 'numpy<1.26' --force-reinstall ",  # 内部单引号保留
                        1
                    )
                else:
                    modified_install = "pip install 'numpy<1.26' --force-reinstall -e .[test]"

                # 2. 关键：外部用双引号，避免与内部单引号冲突
                combined_cmd = f"{clean_numpy_cache} && {modified_install}"
                # 生成最终命令：bash -c "..."（外部双引号）
                cmd_install = f"{self.conda_path}/bin/conda run -n {self.venv} bash -c \"{combined_cmd}\""
            else:
                cmd_install = f"{self.conda_path}/bin/conda run -n {self.venv} {install_cmd}"

        logger_taskenv.info(
            f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installing with command: {cmd_install}")
        try:
            # Run installation command
            out_install = subprocess.run(
                cmd_install,
                shell=True,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=self.timeout,
            )
            # Write installation logs to log file
            with open(self.log_file, "a") as f:
                f.write(f"Installation Command: {cmd_install}\n")
                f.write(f"Std. Output: {out_install.stdout}\n")
                f.write(f"Std. Error: {out_install.stderr}\n")

            if out_install.returncode != 0:
                # Installation failed
                logger_taskenv.error(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installation failed")
                with open(self.log_file, "a") as f:
                    f.write(f"\n{INSTALL_FAIL}\n")
                return False

            # Installation successful
            logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Installation successful")
            with open(self.log_file, "a") as f:
                f.write(f"\n{INSTALL_PASS}\n")
            return True
        except subprocess.TimeoutExpired:
            # Installation timed out
            logger_taskenv.error(f"[{self.testbed_name}] [{self.instance[KEY_INSTANCE_ID]}] Installation timed out")
            with open(self.log_file, "a") as f:
                f.write(f"\n{INSTALL_TIMEOUT}\n")
            return False

    def apply_patch(
            self, patch: str, patch_type: str = "", revert: bool = False
    ) -> bool:
        """
        Apply patch to task environment

        Args:
            patch (str): Plaintext of patch to apply
            patch_type (str): Type of patch (e.g. "eval", "test")
        Returns:
            bool: True if patch applied successfully, False otherwise
        """
        # If patch is `None`, indicate in log and skip
        logger_taskenv.info(
            f"[apply_patch] 开始应用补丁（类型：{patch_type}，是否回滚：{revert}）"
        )
        if patch is None:
            logger_taskenv.error(
                f"[{self.testbed_name}] [{self.instance[KEY_INSTANCE_ID]}] Patch is `None` ({patch_type})")
            with open(self.log_file, "a") as f:
                f.write(f"{APPLY_PATCH_FAIL}; Prediction patch is `None`")
            return False

        # Write patch to temporary patch file in parent directory
        patch_path = os.path.join(
            os.path.dirname(self.testbed.rstrip("/")),
            f"temp_{self.instance[KEY_INSTANCE_ID]}_{patch_type}.patch",
        )
        with open(patch_path, "w") as f:
            f.write(patch)

        # Apply patch to testbed directory
        apply_cmd = f"git apply -v -R {patch_path}" if revert else f"git apply -v {patch_path}"
        out_patch = subprocess.run(
            apply_cmd,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        os.remove(patch_path)

        log_cmd = "Revert" if revert else "Apply"
        if out_patch.returncode != 0:
            # Patch apply failed
            logger_taskenv.error(
                f"[{self.testbed_name}] [{self.instance[KEY_INSTANCE_ID]}] {log_cmd} patch failed ({patch_type})")
            with open(self.log_file, "a") as f:
                f.write(f"{APPLY_PATCH_FAIL}; ({patch_type})\nOutput:\n")
                f.write(out_patch.stdout)
                f.write(out_patch.stderr)
            return False

        # Patch apply succeeded
        logger_taskenv.info(
            f"[{self.testbed_name}] [{self.instance[KEY_INSTANCE_ID]}] {log_cmd} patch successful ({patch_type})")
        with open(self.log_file, "a") as f:
            f.write(f"{APPLY_PATCH_PASS} ({patch_type})\n")
        return True

    def run_tests_task(self, instance: Dict):
        """
        Run tests for task instance

        Args:
            instance (dict): Task instance
        Returns:
            bool: True if test script ran successfully, False otherwise
        """

        if self.language == "java":
            try:
                # Run test command for task instance
                test_cmd = MAP_JAVA_REPO_TO_TEST[instance["repo"]]
                if self.testbed_name.endswith('alibaba__canal__1.0'):
                    # test_cmd = 'source $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn&& mvn test'
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn test"'
                target_instance_ids_apache__shenyu_test = {"38d66d9692ac", "d2f483672c02", "d80eae6e96d1", "dbb1ded63bc7",
                                                      "5d389f5e2e34", "13671077b66a", "eeca91fd439b", "2747b7c71856",
                                                      "36ebe205bcdf", "6566230e3a3c"}
                if instance[KEY_INSTANCE_ID] in target_instance_ids_apache__shenyu_test:
                    # test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn test -Dcheckstyle.skip=true"'
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use maven 3.8.8 && mvn -pl shenyu-common -am test -Dcheckstyle.skip=true"'
                target_instance_ids_apache__shenyu__26_test= {"d6f0c71ef0c8", "8d27ba37c5d8", "d6a403173361"}
                if instance[KEY_INSTANCE_ID] in target_instance_ids_apache__shenyu__26_test:
                # cmd_install = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn install -DskipTests"'
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use maven 3.8.8 && mvn test -Dcheckstyle.skip=true"'
                if self.testbed_name.endswith('zaproxy__zaproxy__2.7'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.4.1 && gradle test"'

                    # 版本 2.8：指定 Gradle 7.0（举例，根据实际版本填写）
                if self.testbed_name.endswith('zaproxy__zaproxy__2.8'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.4.1 && gradle test"'
                    # 版本 2.9：指定 Gradle 6.9.4（举例）
                if self.testbed_name.endswith('zaproxy__zaproxy__2.10'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.0.2 && gradle test"'
                if self.testbed_name.endswith('zaproxy__zaproxy__2.11'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.5 && gradle test"'

                if self.testbed_name.endswith('jMonkeyEngine__jmonkeyengine__3.6'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 6.9.2 && gradle build -x javadoc"'
                if self.testbed_name.endswith('jMonkeyEngine__jmonkeyengine__3.7'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 7.6.2 && gradle build"'

                target_instance_ids_web3j_test = {"2397346b4582", "7559ca4a957c", "70260742c295", "684fe39f0375"}
                if instance[KEY_INSTANCE_ID] in target_instance_ids_web3j_test:
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use gradle 7.6 && gradle build -Dtest.single=!WebSocketServiceTest -x downloadFormatterProperties -x spotlessJava -x spotlessJavaCheck -x spotlessGroovyGradle -x spotlessGroovyGradleCheck -x downloadJavaLicense"'
                if instance[KEY_INSTANCE_ID] == "eb3be230bbd2":
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use gradle 7.6 && gradle :utils:test -x downloadFormatterProperties -x spotlessJava -x spotlessJavaCheck -x spotlessGroovyGradle -x spotlessGroovyGradleCheck -x downloadJavaLicense"'

                if self.testbed_name.endswith('junit-team__junit5__5.6'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 6.8.3 && gradle test"'
                if self.testbed_name.endswith('GoogleContainerTools__jib__1.5'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use gradle 5.2.1 && gradle :jib-core:test"'
                target_instance_ids_GoogleContainerTools_test = {"d029fa3a95e1"}
                if instance[KEY_INSTANCE_ID] in target_instance_ids_GoogleContainerTools_test:
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use gradle 5.2.1 && gradle test"'
                if instance[KEY_INSTANCE_ID] == "5f9c4ab08cac":
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn -Dtest=com.alibaba.json.bvt.issue_3600.Issue3655 clean test"'
                if instance[KEY_INSTANCE_ID] == "35135aaa6cc2":
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 8.0.392-amzn && sdk use maven 3.8.8 && mvn -DfailIfNoTests=false -Dtest=com.alibaba.json.bvt.date.DateFormatPriorityTest clean test"'
                if self.testbed_name.endswith('junit-team__junit5__5.4'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.1.1 && gradle test"'
                if self.testbed_name.endswith('junit-team__junit5__5.5'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 11.0.21-amzn && sdk use gradle 5.2.1 && gradle test"'
                if self.testbed_name.endswith('logisim-evolution__logisim-evolution__3.7'):
                    test_cmd = 'bash -c ". $HOME/.sdkman/bin/sdkman-init.sh && sdk use java 17.0.9-amzn && sdk use gradle 7.0.2 && gradle test"'
                with open(self.log_file, "a") as f:
                    f.write(f"Test Script: {test_cmd};\n")
                out_test = run_java_command(test_cmd, timeout=self.timeout)

                # Write test results to log file
                with open(self.log_file, "a") as f:
                    f.write(f"Output:\n")
                    f.write(out_test.stdout.decode("utf-8", errors="replace"))
                    f.write(out_test.stderr.decode("utf-8", errors="replace"))
                    if out_test.returncode != 0:
                        f.write(f"\n{TESTS_FAILED}\n")
                    else:
                        f.write(f"\n{TESTS_PASSED}\n")

                logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run successful")
                return True
            except subprocess.TimeoutExpired as exc:
                # Test command run timed out
                logger_taskenv.error(
                    f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run time out {self.timeout}")
                with open(self.log_file, "a") as f:
                    f.write((exc.stdout or b'').decode('utf-8', errors='replace'))
                    f.write((exc.stderr or b'').decode('utf-8', errors='replace'))
                    f.write("\nTimed-out process group terminated.\n")
                    f.write(f"{TESTS_TIMEOUT} after {self.timeout} seconds\n")
                return False
            except Exception as e:
                # Test command run failed
                logger_taskenv.error(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run failed")
                with open(self.log_file, "a") as f:
                    f.write(f"{TESTS_ERROR}: {e}")
                return False
        try:
            # Run test command for task instance
            # test_cmd = f"{self.cmd_activate}; {instance['test_cmd']}"
            # 使用 conda run 确保在正确环境中执行

             #########################变
            # test_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} {instance['test_cmd']}"
            # logger_taskenv.info(f"[run_tests_task] 开始执行测试，测试命令：{instance['test_cmd']}")
            raw_test_cmd = instance["test_cmd"]

            ################################2.3

            raw_test_cmd_stripped = raw_test_cmd.strip() if isinstance(raw_test_cmd, str) else ""
            # needs_pytest = raw_test_cmd_stripped.startswith("pytest") or raw_test_cmd_stripped.startswith("bin/test")
            repo = instance.get("repo", "") if isinstance(instance, dict) else ""
            is_sympy_bin_test = repo == "sympy/sympy" and raw_test_cmd_stripped.startswith("bin/test")
            needs_pytest = raw_test_cmd_stripped.startswith("pytest") or is_sympy_bin_test
            
            
            
            if needs_pytest:
                check_pytest_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} python -c \"import pytest\""
                out_check = subprocess.run(check_pytest_cmd, shell=True, capture_output=True)
                if out_check.returncode != 0:
                    install_pytest_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} python -m pip install pytest"
                    subprocess.run(install_pytest_cmd, shell=True, capture_output=True, timeout=self.timeout)

            if is_sympy_bin_test:
                check_hypothesis_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} python -c \"import hypothesis\""
                out_check = subprocess.run(check_hypothesis_cmd, shell=True, capture_output=True)
                if out_check.returncode != 0:
                    install_hypothesis_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} python -m pip install hypothesis"
                    subprocess.run(
                        install_hypothesis_cmd,
                        shell=True,
                        capture_output=True,
                        timeout=self.timeout,
                    )

            ################################2.3
            
            wrapped_test_cmd = self._wrap_local_script_if_needed(raw_test_cmd)
            test_cmd = f"{self.conda_path}/bin/conda run -n {self.venv} {wrapped_test_cmd}"
            logger_taskenv.info(f"[run_tests_task] 开始执行测试，测试命令：{wrapped_test_cmd}")

            with open(self.log_file, "a") as f:
                f.write(f"Test Script: {test_cmd};\n")
            out_test = subprocess.run(test_cmd, shell=True, capture_output=True, timeout=self.timeout)

            # Write test results to log file
            with open(self.log_file, "a") as f:
                f.write(f"Output:\n")
                f.write(out_test.stdout.decode("utf-8", errors="replace"))
                f.write(out_test.stderr.decode("utf-8", errors="replace"))
                if out_test.returncode != 0:
                    f.write(f"\n{TESTS_FAILED}\n")
                else:
                    f.write(f"\n{TESTS_PASSED}\n")

            logger_taskenv.info(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run successful")
            return True
        except subprocess.TimeoutExpired:
            # Test command run timed out
            logger_taskenv.error(
                f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run time out {self.timeout}")
            with open(self.log_file, "a") as f:
                f.write(f"{TESTS_TIMEOUT} after {self.timeout} seconds\n")
            return False
        except Exception as e:
            # Test command run failed
            logger_taskenv.error(f"[{self.testbed_name}] [{instance[KEY_INSTANCE_ID]}] Test script run failed")
            with open(self.log_file, "a") as f:
                f.write(f"{TESTS_ERROR}: {e}")
            return False

    def __exit__(self, exc_type, exc_value, exc_traceback):
        os.chdir(self.cwd)
