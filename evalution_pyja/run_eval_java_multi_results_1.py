"""
Modified evaluation script:
1. For each instance in instances_path JSON:
   - reset -> install -> apply test patch -> apply gold patch
2. For each result file in JAVA_RESULT_PATHS:
   - replace with generated code -> run tests -> save log to output_root/{strategy__model}/{instance_id}.log
Only LLM-generated code test results are logged.
"""

import argparse
import json
import os
import tempfile
import shutil
from multiprocessing import Pool, cpu_count

from constants import TESTS_ERROR
from context_manager_java_1 import TaskEnvContextManager, TestbedContextManager, logger_taskenv

# JAVA_RESULT_PATHS = [
#     r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_gpt.jsonl"
# ]

JAVA_RESULT_PATHS = [
    r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_minimax.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_minimax.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_gpt.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_import_gpt.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sim_gpt.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sibling_gpt.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_minimax.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_import_minimax.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sim_minimax.jsonl",
    r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sibling_minimax.jsonl",
    # Add the 4 minimax static Java result paths here when they exist.
]

# JAVA_RESULT_PATHS = [
#     r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_gemini.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_minimax.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_gemini.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/retrieval_based_approach/retrieval_results_java_minimax.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_gemini.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_import_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_import_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_import_gemini.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sim_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sim_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sim_gemini.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sibling_claude.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sibling_gpt.jsonl",
#     r"/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_sibling_gemini.jsonl",
#     # Add the 4 minimax static Java result paths here when they exist.
# ]
def backup_instance_logs(src_root, safe_output_root, result_sets, instance_id, output_root):
    """
    src_root: 当前 testbed 副本的根目录（即日志所在目录）
    """
    log_dir_name = os.path.basename(output_root)  # "log_Java_multi"
    for result_set in result_sets:
        src_file = os.path.join(src_root, log_dir_name, result_set["name"], f"{instance_id}.log")
        if not os.path.exists(src_file):
            continue
        dst_dir = os.path.join(safe_output_root, result_set["name"])
        os.makedirs(dst_dir, exist_ok=True)
        dst_file = os.path.join(dst_dir, f"{instance_id}.log")
        shutil.copy2(src_file, dst_file)

def validate_args(args):
    if not os.path.exists(args.instances_path):
        raise ValueError(f"Could not find instances file at {args.instances_path}")
    if args.path_conda is not None and not os.path.exists(args.path_conda):
        raise ValueError(f"Could not find conda installation at {args.path_conda}")
    if args.testbed is not None and not os.path.exists(args.testbed):
        raise ValueError(f"Could not find testbed at {args.testbed}")
    if args.temp_dir is not None and not os.path.exists(args.temp_dir):
        raise ValueError(f"Could not find temporary directory at {args.temp_dir}")
    if args.timeout is not None and args.timeout < 0:
        raise ValueError("Timeout must be a positive integer")
    if args.num_workers is not None and args.num_workers < 1:
        raise ValueError("Number of workers must be a positive integer")


def load_instances(path):
    if any(path.endswith(suffix) for suffix in [".jsonl", ".jsonl.all"]):
        instances = []
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    instances.append(json.loads(line))
        return instances

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_jsonl(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def normalize_result_name(filename):
    name = filename
    for suffix in [".jsonl.all", ".jsonl", ".json"]:
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


MODEL_NAMES = ("claude", "gpt", "gemini", "minimax")


def infer_result_identity(path):
    filename = os.path.basename(path)
    lower_name = filename.lower()
    if "java" not in lower_name:
        return None

    model = None
    stem = normalize_result_name(filename).lower()
    for candidate in MODEL_NAMES:
        if stem.endswith("_" + candidate) or stem == candidate or ("_" + candidate + "_") in stem:
            model = candidate
            break
    if model is None:
        return None

    parent = os.path.basename(os.path.dirname(path)).lower()
    strategy = None
    if parent == "no_rag_approach":
        strategy = "norag"
    elif parent == "retrieval_based_approach":
        strategy = "retrieval"
    elif parent == "static_based_approach":
        if "local_import" in stem:
            strategy = "local_import"
        elif "local_sibling" in stem:
            strategy = "local_sibling"
        elif "local_sim" in stem:
            strategy = "local_sim"
        elif "local" in stem:
            strategy = "local"

    if strategy is None:
        return None

    return {
        "strategy": strategy,
        "model": model,
        "dir_name": f"{strategy}__{model}",
    }


def load_result_sets():
    result_sets = []
    seen_dir_names = set()
    for path in JAVA_RESULT_PATHS:
        if not os.path.exists(path):
            raise ValueError(f"Configured result path does not exist: {path}")
        filename = os.path.basename(path)
        identity = infer_result_identity(path)
        if identity is None:
            raise ValueError(f"Could not infer strategy/model from path: {path}")
        rows = load_jsonl(path) if filename.endswith((".jsonl", ".jsonl.all")) else load_instances(path)
        code_map = {}
        for row in rows:
            instance_id = row.get("instance_id")
            code = row.get("code")
            if instance_id is not None and code is not None:
                code_map[instance_id] = code
        if identity["dir_name"] in seen_dir_names:
            raise ValueError(f"Duplicate result identity detected for {identity['dir_name']}: {path}")
        seen_dir_names.add(identity["dir_name"])
        result_sets.append(
            {
                "name": identity["dir_name"],
                "strategy": identity["strategy"],
                "model": identity["model"],
                "source_path": path,
                "code_map": code_map,
            }
        )
    if not result_sets:
        raise ValueError("No configured result files found.")
    return result_sets


def seed_log(log_file, text=""):
    with open(log_file, "w", encoding="utf-8") as f:
        if text:
            f.write(text)
            if not text.endswith("\n"):
                f.write("\n")


def append_log(log_file, text):
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(text)
        if text and not text.endswith("\n"):
            f.write("\n")


def run_baseline(tcm, task_instance):
    """
    Run baseline steps: reset -> install -> apply test patch -> apply gold patch.
    Returns True if all steps succeed, False otherwise.
    """
    steps = [
        ("reset_task_env", lambda: tcm.reset_task_env(task_instance)),
        ("run_install_task", lambda: tcm.run_install_task(task_instance)),
        ("apply_test_patch", lambda: tcm.apply_patch(task_instance["test_patch"], patch_type="test")),
        ("apply_gold_patch", lambda: tcm.apply_patch(task_instance["patch"], patch_type="gold")),
    ]
    for step_name, step_func in steps:
        result = step_func()
        if not result:
            logger_taskenv.error(f"[{task_instance['instance_id']}] baseline step failed: {step_name}")
            return False
    return True


def evaluate_result_set(tcm, task_instance, gold_file_content, result_set, output_root):
    """
    Replace with generated code and run tests.
    Only LLM test results are logged to output_root/{name}/{instance_id}.log
    """
    output_dir = os.path.join(output_root, result_set["name"])
    os.makedirs(output_dir, exist_ok=True)

    log_file = os.path.join(output_dir, f"{task_instance['instance_id']}.log")
    seed_log(log_file)  # Start fresh log for LLM results only
    tcm.log_file = log_file

    generated_code = result_set["code_map"].get(task_instance["instance_id"])
    if generated_code is None:
        append_log(log_file, f"{TESTS_ERROR}: missing generated code for this instance")
        return False

    success = False
    try:
        if tcm.replace_with_result(task_instance, generated_code):
            success = tcm.run_tests_task(task_instance)
        else:
            append_log(log_file, f"{TESTS_ERROR}: failed to replace generated code")
            success = False
    finally:
        tcm.restore_instance_file(task_instance, gold_file_content)
    return success


def verify_task_instances(data):
    output_root = data["output_root"]
    safe_output_root = data["safe_output_root"]
    result_sets = data["result_sets"]
    testbed = data["testbed"]
    

    for task_instance in data["task_instances"]:
        with TaskEnvContextManager(
            task_instance,
            data["testbed"],
            data["venv"],
            data["baseline_log_dir"],
            data["conda_path"],
            language="java",
            verbose=data["verbose"],
            timeout=data["timeout"],
        ) as tcm:
            baseline_ok = run_baseline(tcm, task_instance)

            if not baseline_ok:
                for result_set in result_sets:
                    output_dir = os.path.join(output_root, result_set["name"])
                    os.makedirs(output_dir, exist_ok=True)
                    log_file = os.path.join(output_dir, f"{task_instance['instance_id']}.log")
                    seed_log(log_file)
                    append_log(log_file, f"{TESTS_ERROR}: baseline steps failed (reset/install/test/gold)")
                continue

            gold_file_content = tcm.read_instance_file(task_instance)

            for result_set in result_sets:
                evaluate_result_set(
                    tcm,
                    task_instance,
                    gold_file_content,
                    result_set,
                    output_root,
                )
            current_repo_root=os.getcwd()
        # 关键：当前 instance 处理完毕，立刻把日志从 testbed 搬到安全位置
            backup_instance_logs(
                src_root=current_repo_root,
                safe_output_root=data["safe_output_root"], 
                result_sets=data["result_sets"], 
                instance_id=task_instance["instance_id"], 
                output_root=data["output_root"]
            )


def setup_testbed(data):
    with TestbedContextManager(
        data["task_instances"],
        data["baseline_log_dir"],
        path_conda=data["path_conda"],
        testbed=data["testbed"],
        temp_dir=data["temp_dir"],
        timeout=data["timeout"],
        verbose=data["verbose"],
        language="java",
    ) as tcm:
        distributed_task_list = tcm.get_distributed_tasks()
        for task in distributed_task_list:
            task["output_root"] = data["output_root"]
            task["safe_output_root"] = data["safe_output_root"]  # 加这行
            task["result_sets"] = data["result_sets"]
            task["baseline_log_dir"] = data["baseline_log_dir"]

        if len(distributed_task_list) == 1 or data["num_workers"] == 1:
            for task in distributed_task_list:
                verify_task_instances(task)
            return

        pool_size = min(len(distributed_task_list), data["num_workers"])
        pool = Pool(processes=1)
        pool.map(verify_task_instances, distributed_task_list)
        pool.close()
        pool.join()


def main(args):
    if args.num_workers is None:
        args.num_workers = cpu_count()

    task_instances = load_instances(args.instances_path)
    result_sets = load_result_sets()
    
    # 关键：在原始工作目录下计算绝对路径
    safe_output_root = os.path.abspath(args.output_root)
    os.makedirs(args.output_root, exist_ok=True)

    for result_set in result_sets:
        os.makedirs(os.path.join(args.output_root, result_set["name"]), exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="java_baseline_") as baseline_log_dir:
        data = {
            "task_instances": task_instances,
            "path_conda": args.path_conda,
            "testbed": args.testbed,
            "temp_dir": args.temp_dir,
            "timeout": args.timeout,
            "verbose": args.verbose,
            "num_workers": args.num_workers,
            "baseline_log_dir": baseline_log_dir,
            "output_root": args.output_root,        # 相对路径，baseline 正常跑
            "safe_output_root": safe_output_root,   # 绝对路径，备份用
            "result_sets": result_sets,
        }
        setup_testbed(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--instances_path", required=True, help="Path to task instances file.")
    parser.add_argument("--output_root", required=True, help="Directory to write per-result logs.")
    parser.add_argument("--path_conda", type=str, help="(Optional) Path to miniconda3 or anaconda installation")
    parser.add_argument("--testbed", type=str, help="(Optional) Path to testbed directory")
    parser.add_argument("--temp_dir", type=str, help="(Optional) Path to temporary directory for storing virtual envs")
    parser.add_argument("--timeout", type=int, default=None, help="(Optional) Timeout in seconds")
    parser.add_argument("--verbose", action="store_true", help="(Optional) Verbose mode")
    parser.add_argument("--num_workers", type=int, default=None, help="(Optional) Number of workers")
    args = parser.parse_args()
    validate_args(args)
    main(args)