import argparse, os, json

from context_manager_java_1 import TaskEnvContextManager, TestbedContextManager,logger_taskenv
from multiprocessing import Pool, cpu_count
from typing import Dict
from utils import get_instances, split_instances, DotDict
import subprocess


SKIP_INSTANCES = {"pytest-dev/pytest": ["6387", "7956",  "3805"]}


def validate_args(args):
    """
    Validation for command line arguments
    """
    if not os.path.exists(args.instances_path):
        raise ValueError(f"Could not find instances file at {args.instances_path}")
    if not os.path.exists(args.log_dir):
        raise ValueError(f"Could not find log directory at {args.log_dir}")

    # If value is provided, check that the paths exist
    if args.path_conda is not None and not os.path.exists(args.path_conda):
        raise ValueError(f"Could not find conda installation at {args.path_conda}")
    if args.testbed is not None and not os.path.exists(args.testbed):
        raise ValueError(f"Could not find testbed at {args.testbed}")
    if args.temp_dir is not None and not os.path.exists(args.temp_dir):
        raise ValueError(f"Could not find temporary directory at {args.temp_dir}")

    # If value is provided, check that it is valid
    if args.timeout is not None and args.timeout < 0:
        raise ValueError(f"Timeout must be a positive integer")
    if args.num_workers is not None and args.num_workers < 1:
        raise ValueError(f"Number of workers must be a positive integer")
    if args.language not in ["python","java"]:
        raise ValueError(f"Only python and java supproted")

def load_jsonl(fname):
        with open(fname, 'r', encoding='utf8') as f:
            lines = []
            for line in f:
                lines.append(json.loads(line))
            return lines

def dump_jsonl(obj, fname):
    with open(fname, 'w', encoding='utf8') as f:
        for item in obj:
            f.write(json.dumps(item) + '\n')


def get_log_prefix_before_llm(log_file: str):
    """
    Reuse existing log content up to the gold-test result.
    Keep the first 5 marker lines:
    1) init result
    2) test patch apply
    3) first test result
    4) gold patch apply
    5) second test result
    """
    if not os.path.exists(log_file):
        return None

    with open(log_file, "r", encoding="utf-8", errors="replace") as f:
        lines = f.readlines()

    marker_count = 0
    prefix_end = None
    for idx, line in enumerate(lines):
        if line.strip().startswith(">>>>>"):
            marker_count += 1
            if marker_count == 5:
                prefix_end = idx + 1
                break

    if prefix_end is None:
        return None

    return "".join(lines[:prefix_end])


def _switch_log_file(tcm, target_log_file: str):
    tcm.log_file = target_log_file
    return True

def verify_task_instances(data: Dict):
    """
    Sets up task environment context manager. Each task instance is then
    installed and validated within the context manager.

    Args:
        data: Dict containing task instances and other data
            task_instances: List of task instances
            + setup_testbed args
    """
    data_dict = DotDict(data)
    # time = ""
    # if "before" in data_dict.log_dir:
    #     time = "before"
    # if "after" in data_dict.log_dir:
    #     time = "after"

    # generated_result = './Testbed/prompts/brief/'+'results_Java'+time+'_deepchat.jsonl'
    # generated_result = './llm_results/results__deepchat.jsonl'
    # generated_result = './llm_results/results_Java_deepchat.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/retrieval_based_approach/results__deepchat__retrieval.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/static_based_approach/results__deepchat__static__local.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/static_based_approach/results__deepchat__static__local__import.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/static_based_approach/results_s_deepchat__static__local__sibling.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/static_based_approach/results__deepchat__static__local__sim.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/api_recommendation_approach/results_deepseek_oracle_api_recommend.jsonl'
    # generated_result = '/home/asus/gxy/HumanEvo/api_recommendation_approach/results_deepseek_oracle_api_recommend_single.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach/results__deeepchat__api__recommend_9.jsonl'
    
    
    # generated_result = '/data/GuoXY/gxy/HumanEvo/no_rag_approach/results_Java_deepchat_1.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach_java/results__deeepchat__class_summary__recommend_3.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/static_based_approach/results__deepchat__static__local__java.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/static_based_approach/results__deepchat__static__local__import__java.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/static_based_approach/results__deepchat__static__local__sibling__java_1.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach_java/results__deeepchat__class_summary__recommend_4.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach_java/results_java_claude_class_summary.jsonl'
    generated_result = '/data/GuoXY/gxy/HumanEvo/static_based_approach/static_results_java_local_gpt.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach_java/results_deepseek_oracle_api_recommend_single_java.jsonl'
    # generated_result = '/data/GuoXY/gxy/HumanEvo/api_recommendation_approach_java/results__deeepchat__class_summary__recommend_2.jsonl'
    results = load_jsonl(generated_result)
    generated_code = {}
    for result in results:
        generated_code[result['instance_id']] = result['code']  


    for task_instance in data_dict.task_instances:
        log_file = os.path.join(data_dict.log_dir, f"{task_instance['instance_id']}.log")
        reusable_log_prefix = get_log_prefix_before_llm(log_file)
        with TaskEnvContextManager(
            task_instance,
            data_dict.testbed,
            data_dict.venv,
            data_dict.log_dir,
            data_dict.conda_path,
            language="java",
            verbose=data_dict.verbose,
            timeout=data_dict.timeout,
            log_seed_text=reusable_log_prefix,
        ) as tcm:

            if reusable_log_prefix is not None:
                logger_taskenv.info(
                    f"[{task_instance['instance_id']}] 检测到可复用的前两轮日志，将跳过前两次测试，仅刷新LLM测试结果"
                )
                original_log_file = tcm.log_file
                muted_log_file = os.path.join(
                    os.path.dirname(original_log_file),
                    f".{task_instance['instance_id']}.baseline_rebuild.log",
                )

                steps = [
                    ("重置任务环境", lambda: tcm.reset_task_env(task_instance)),
                    ("执行安装任务", lambda: tcm.run_install_task(task_instance)),
                    ("应用test类型补丁", lambda: tcm.apply_patch(task_instance["test_patch"], patch_type="test")),
                    ("应用gold类型补丁", lambda: tcm.apply_patch(task_instance["patch"], patch_type="gold")),
                    ("切回正式日志文件", lambda: _switch_log_file(tcm, original_log_file)),
                    ("替换为大模型生成代码",
                     lambda: tcm.replace_with_result(task_instance, generated_code[task_instance['instance_id']])),
                    ("第三次测试（llm生成代码后）", lambda: tcm.run_tests_task(task_instance))
                ]
                tcm.log_file = muted_log_file
            else:
                steps = [
                    ("重置任务环境", lambda: tcm.reset_task_env(task_instance)),
                    ("执行安装任务", lambda: tcm.run_install_task(task_instance)),
                    ("应用test类型补丁", lambda: tcm.apply_patch(task_instance["test_patch"], patch_type="test")),
                    ("第一次测试（仅test补丁后）", lambda: tcm.run_tests_task(task_instance)),  # 验证初始问题
                    ("应用gold类型补丁", lambda: tcm.apply_patch(task_instance["patch"], patch_type="gold")),
                    ("第二次测试（仅gold补丁后）", lambda: tcm.run_tests_task(task_instance)),  # 新增：gold基准测试
                    ("替换为大模型生成代码",
                     lambda: tcm.replace_with_result(task_instance, generated_code[task_instance['instance_id']])),
                    ("第三次测试（llm生成代码后）", lambda: tcm.run_tests_task(task_instance))  # 大模型效果测试
                ]

            # 执行所有步骤（不中断，记录结果）
            step_results = []
            for step_name, step_func in steps:
                try:
                    logger_taskenv.info(f"[开始] {step_name}")
                    result = step_func()
                    step_results.append(result)
                    logger_taskenv.info(f"[{'成功' if result else '失败'}] {step_name}")
                except Exception as e:
                    step_results.append(False)
                    logger_taskenv.error(f"[异常] {step_name}：{str(e)}", exc_info=True)

            if reusable_log_prefix is not None:
                muted_log_file = os.path.join(
                    data_dict.log_dir,
                    f".{task_instance['instance_id']}.baseline_rebuild.log",
                )
                if os.path.exists(muted_log_file):
                    os.remove(muted_log_file)

            # # 汇总关键对照结果（第二次vs第三次测试） 
            # gold_test_result = step_results[5]  # 步骤6：仅gold补丁测试结果
            # lm_test_result = step_results[7]  # 步骤8：gold+生成代码测试结果
            # logger_taskenv.info(f"===== 大模型能力对照结果 =====")
            # logger_taskenv.info(f"仅gold补丁测试结果：{'通过' if gold_test_result else '失败'}")
            # logger_taskenv.info(f"gold+大模型代码测试结果：{'通过' if lm_test_result else '失败'}")
            # if not gold_test_result and lm_test_result:
            #     logger_taskenv.info(f"结论：大模型生成代码修复了核心问题，贡献显著！")
            # elif gold_test_result and lm_test_result:
            #     logger_taskenv.info(f"结论：gold补丁已解决问题，大模型代码未产生额外贡献")
            # else:
            #     logger_taskenv.info(f"结论：大模型代码未有效修复问题，需进一步排查")

            # # 定义完整步骤列表（前两步为核心前置步骤，失败则中断）
            # steps = [
            #     ("重置任务环境", lambda: tcm.reset_task_env(task_instance)),
            #     ("执行安装任务", lambda: tcm.run_install_task(task_instance)),
            #     ("应用test类型补丁", lambda: tcm.apply_patch(task_instance["test_patch"], patch_type="test")),
            #     ("第一次测试（仅test补丁后）", lambda: tcm.run_tests_task(task_instance)),  # 验证初始问题
            #     ("应用gold类型补丁", lambda: tcm.apply_patch(task_instance["patch"], patch_type="gold")),
            #     ("第二次测试（仅gold补丁后）", lambda: tcm.run_tests_task(task_instance)),  # 新增：gold基准测试
            #     ("替换为大模型生成代码",
            #      lambda: tcm.replace_with_result(task_instance, generated_code[task_instance['instance_id']])),
            #     ("第三次测试（gold+生成代码后）", lambda: tcm.run_tests_task(task_instance))  # 大模型效果测试
            # ]
            #
            # step_results = []  # 记录所有步骤执行结果
            # interrupt_flag = False  # 标记是否需要中断任务
            #
            # # 1. 优先执行前两步核心前置步骤（失败则中断）
            # for idx in [0, 1]:  # 仅处理“重置任务环境”（索引0）和“执行安装任务”（索引1）
            #     step_name, step_func = steps[idx]
            #     try:
            #         logger_taskenv.info(f"[开始] {step_name}（核心前置步骤）")
            #         result = step_func()
            #         step_results.append(result)
            #         if result:
            #             logger_taskenv.info(f"[成功] {step_name}")
            #         else:
            #             logger_taskenv.error(f"[失败] {step_name}，将中断当前任务，切换到下一个实例")
            #             interrupt_flag = True
            #             break  # 失败直接跳出前两步循环
            #     except Exception as e:
            #         step_results.append(False)
            #         logger_taskenv.error(f"[异常] {step_name}执行出错（将中断任务）：{str(e)}", exc_info=True)
            #         interrupt_flag = True
            #         break  # 抛异常也中断
            #
            # # 2. 若前两步都成功，继续执行后续步骤（不中断，记录所有结果）
            # if not interrupt_flag:
            #     for idx in range(2, len(steps)):  # 从第三步开始执行（索引2及以后）
            #         step_name, step_func = steps[idx]
            #         try:
            #             logger_taskenv.info(f"[开始] {step_name}")
            #             result = step_func()
            #             step_results.append(result)
            #             logger_taskenv.info(f"[{'成功' if result else '失败'}] {step_name}")
            #         except Exception as e:
            #             step_results.append(False)
            #             logger_taskenv.error(f"[异常] {step_name}：{str(e)}", exc_info=True)
            #
            #     # # 3. 前两步成功且后续步骤执行完，汇总关键对照结果
            #     # if len(step_results) >= 8:  # 确保所有步骤都有结果记录
            #     #     gold_test_result = step_results[5]  # 步骤6：仅gold补丁测试结果（索引5）
            #     #     lm_test_result = step_results[7]  # 步骤8：gold+生成代码测试结果（索引7）
            #     #     logger_taskenv.info(f"\n===== 大模型能力对照结果 =====")
            #     #     logger_taskenv.info(f"仅gold补丁测试结果：{'通过' if gold_test_result else '失败'}")
            #     #     logger_taskenv.info(f"gold+大模型代码测试结果：{'通过' if lm_test_result else '失败'}")
            # else:
            #     # 前两步失败，仅汇总已执行步骤的失败情况
            #     failed_steps = [
            #         f"步骤{idx + 1}：{steps[idx][0]}"
            #         for idx in range(len(step_results))
            #         if not step_results[idx]
            #     ]
            #     logger_taskenv.warning(f"\n当前任务已中断！已执行步骤中失败的有：{', '.join(failed_steps)}")
            #
            # # 最终提示：是否切换到下一个实例
            # if interrupt_flag:
            #     logger_taskenv.info(f"[任务切换] 当前实例因核心前置步骤失败，已自动切换到下一个任务实例\n")



            # if (
            #     not tcm.reset_task_env(task_instance)
            #     or not tcm.run_install_task(task_instance)
            #     or not tcm.apply_patch(task_instance["test_patch"], patch_type="test")
            #     or not tcm.run_tests_task(task_instance)
            #     or not tcm.apply_patch(task_instance["patch"], patch_type="gold")
            #     or not tcm.replace_with_result(task_instance,generated_code[task_instance['instance_id']])
            #     or not tcm.run_tests_task(task_instance)
            # ):
            #     continue


def setup_testbed(data: Dict):
    """
    Creates testbed context manager and runs verify_task_instances in parallel
     
    Args:
        data: Dict containing task instances and other data
            task_instances: List of task instances
            log_dir: Path to log directory
            path_conda: Path to miniconda3 or anaconda installation
            testbed: Path to testbed directory
            temp_dir: Path to temporary directory for storing virtual envs
            timeout: Timeout (seconds) for testing script execution
            verbose: Verbose mode
    """
    data_dict = DotDict(data)
    with TestbedContextManager(
        data_dict.task_instances,
        data_dict.log_dir,
        path_conda=data_dict.path_conda,
        testbed=data_dict.testbed,
        temp_dir=data_dict.temp_dir,
        timeout=data_dict.timeout,
        verbose=data_dict.verbose,
        language=data_dict.language,
    ) as tcm:
        distributed_task_list = tcm.get_distributed_tasks()
        for task_list in distributed_task_list:
            print(
                f"{task_list['testbed']}: {len(task_list['task_instances'])} instances"
            )

        if len(distributed_task_list) == 1:
            data_dict.func(distributed_task_list[0])
            return
        print(len(distributed_task_list))
        #在java的时候用pool = Pool(processes=4)
        pool = Pool(processes=4)
        pool.map(data_dict.func, distributed_task_list)
        pool.close()
        pool.join()

def main(args):
    """
    Splits task instances into multiple groups if num_workers > 1
    """
    if args.num_workers is None:
        args.num_workers = cpu_count()

    task_instances = get_instances(args.instances_path)
    task_instances_groups = split_instances(task_instances, args.num_workers)

    data_groups = [
        {
            "task_instances": g,
            "func": verify_task_instances,
            **vars(args),
        }
        for g in task_instances_groups
    ]

    for group in data_groups:
        del group["instances_path"]

    if args.num_workers == 1:
        setup_testbed(data_groups[0])
        return

    pool = Pool(processes=args.num_workers)
    pool.map(setup_testbed, data_groups)
    pool.close()
    pool.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--instances_path", type=str, help="Path to candidate task instances file", required=True)
    parser.add_argument("--log_dir", type=str, help="Path to log directory", required=True)
    parser.add_argument("--path_conda", type=str, help="(Optional) Path to miniconda3 or anaconda installation")
    parser.add_argument("--testbed", type=str, help="(Optional) Path to testbed directory")
    parser.add_argument("--temp_dir", type=str, help="(Optional) Path to temporary directory for storing virtual envs")
    parser.add_argument("--timeout", type=int, default=None, help="(Optional) Timeout (seconds) for testing script execution")
    parser.add_argument("--verbose", action="store_true", help="(Optional) Verbose mode")
    parser.add_argument("--num_workers", type=int, default=None, help="(Optional) Number of workers")
    parser.add_argument("--language", type=str, help="The language to test")
    args = parser.parse_args()
    validate_args(args)
    main(args)
    time = ""
    if "before" in args.log_dir:
        time = "before"
    if "after" in args.log_dir:
        time = "after"
    # collect_result(time)
