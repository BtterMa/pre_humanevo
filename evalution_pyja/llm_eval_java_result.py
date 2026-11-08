import os
import re

def get_marker_lines(file_path):
    """辅助函数：提取日志中所有以'>>>>>'开头的行，按出现顺序返回"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            return [line.strip() for line in f if line.strip().startswith('>>>>>')]
    except Exception as e:
        return [f"读取错误：{str(e)}"]


def get_virtual_env_info(file_path):
    """提取日志文件第四行（索引3）中'Virtual Env'后的信息，统一格式为'Virtual Env.:'"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            lines = [line.rstrip('\n').strip() for line in f.readlines()]
        if len(lines) >= 4:
            fourth_line = lines[3]
            if "Virtual Env" in fourth_line:
                env_info = fourth_line.split("Virtual Env:", 1)[-1].strip()
                return f"Virtual Env.: {env_info}"
            else:
                return f"Virtual Env.: 第四行不含'Virtual Env'（内容：{fourth_line[:50]}...）"
        else:
            return f"Virtual Env.: 文件行数不足4行（实际行数：{len(lines)}）"
    except Exception as e:
        return f"Virtual Env.: 读取失败（{str(e)}）"


def get_test_patch_result(marker_lines):
    """获取test patch结果：第3个'>>>>>'行（索引2）"""
    if len(marker_lines) >= 3:
        line = marker_lines[2]
        if line == ">>>>> Some Tests Failed":
            return ("fail", line)
        elif (line == ">>>>> All Tests Passed")or line.startswith(">>>>> Tests Errored: 'utf-8' codec can't decode byte"):
            return ("success", line)
        else:
            return ("unknown", f"非预期结果：{line}")
    else:
        return ("unknown", f"不足3个标记行（实际：{len(marker_lines)}）")


def get_gold_patch_result(marker_lines):
    """获取gold patch结果：第5个'>>>>>'行（索引4）"""
    if len(marker_lines) >= 5:
        line = marker_lines[4]
        if line == ">>>>> Some Tests Failed":
            return ("fail", line)
        elif (line == ">>>>> All Tests Passed")or line.startswith(">>>>> Tests Errored: 'utf-8' codec can't decode byte"):
            return ("success", line)
        else:
            return ("unknown", f"非预期结果：{line}")
    else:
        return ("unknown", f"不足5个标记行（实际：{len(marker_lines)}）")


def get_llm_patch_result(marker_lines):
    """获取llm patch结果：第6个'>>>>>'行（索引5）"""
    if len(marker_lines) >= 6:
        line = marker_lines[5]
        if line == ">>>>> Some Tests Failed":
            return ("fail", line)
        elif (line == ">>>>> All Tests Passed")or line.startswith(">>>>> Tests Errored: 'utf-8' codec can't decode byte"):
            return ("success", line)
        else:
            return ("unknown", f"非预期结果：{line}")
    else:
        return ("unknown", f"不足6个标记行（实际：{len(marker_lines)}）")


def process_log_files(folder_path):
    """处理log文件：输出11项统计总结 + 三类文件（init失败/gold失败/unknown）详情"""
    if not os.path.exists(folder_path):
        print(f"错误：文件夹 '{folder_path}' 不存在！")
        return
    if not os.path.isdir(folder_path):
        print(f"错误：'{folder_path}' 不是一个文件夹！")
        return

    log_files = [f for f in os.listdir(folder_path) if f.endswith('.log')]
    total_files = len(log_files)

    if total_files == 0:
        print(f"文件夹 '{folder_path}' 中没有找到.log文件！")
        return

    # 还原11项统计项
    stats = {
        "init_fail": 0,
        "test_fail_gold_fail_llm_fail": 0,
        "test_fail_gold_fail_llm_success": 0,
        "test_fail_gold_success_llm_fail": 0,
        "test_fail_gold_success_llm_success": 0,
        "test_success_gold_fail_llm_fail": 0,
        "test_success_gold_fail_llm_success": 0,
        "test_success_gold_success_llm_fail": 0,
        "test_success_gold_success_llm_success": 0,
        "unknown": 0
    }

    # 收集三类文件详情：(文件名, Virtual Env信息, 原因)
    init_fail_files = []    # init失败
    gold_fail_files = []    # gold失败（含正常统计中的gold_fail场景）
    unknown_files = []      # 含unknown结果

    print(f"共找到 {total_files} 个.log文件，开始处理：\n")

    for log_file in log_files:
        file_path = os.path.join(folder_path, log_file)
        marker_lines = get_marker_lines(file_path)
        if len(marker_lines) == 7:
            marker_lines = marker_lines[1:]
        env_info = get_virtual_env_info(file_path)  # 统一获取Virtual Env信息

        # 先预计算test和gold结果（用于判断init失败的特殊情况）
        test_result, test_details = get_test_patch_result(marker_lines)
        gold_result, gold_details = get_gold_patch_result(marker_lines)

        # 1. 判断init失败：仅当第一个标记是Init Failed，且test和gold均未成功时，才视为init失败
        is_init_marked_failed = marker_lines and marker_lines[0] == ">>>>> Init Failed"
        is_test_or_gold_success = (test_result == "success") or (gold_result == "success")

        if is_init_marked_failed:
            if not is_test_or_gold_success:
                # 情况1：Init标记失败，且test和gold均未成功 → 视为init失败
                init_fail_files.append({
                    "filename": log_file,
                    "env": env_info,
                    "reason": "第一个标记行为'>>>>> Init Failed'，且test和gold均未成功"
                })
                stats["init_fail"] += 1
                print(f"文件：{log_file} - init失败 | {env_info.split(':', 1)[1].strip()}")
                continue
            else:
                # 情况2：Init标记失败，但test或gold有成功 → 不视为init失败，继续处理
                print(f"文件：{log_file} - init标记失败但test/gold有成功，按正常结果处理 | {env_info.split(':', 1)[1].strip()}")

        # 2. 处理所有非init失败（含上述情况2）：获取三类结果
        llm_result, llm_details = get_llm_patch_result(marker_lines)

        # 收集三类文件详情
        if "unknown" in (test_result, gold_result, llm_result):
            unknown_files.append({
                "filename": log_file,
                "env": env_info,
                "reason": f"test:{test_result} gold:{gold_result} llm:{llm_result}"
            })
            stats["unknown"] += 1
        else:
            # 统计9种组合
            key = f"test_{test_result}_gold_{gold_result}_llm_{llm_result}"
            stats[key] += 1
            # 若gold失败，加入gold_fail_files
            if gold_result == "fail":
                gold_fail_files.append({
                    "filename": log_file,
                    "env": env_info,
                    "reason": gold_details
                })

        # 实时打印进度
        print(f"文件：{log_file} - test:{test_result} gold:{gold_result} llm:{llm_result} | {env_info.split(':', 1)[1].strip()}")

    # 输出11项统计总结（完全按你的格式）
    print("\n" + "=" * 120)
    print("统计总结：")
    print(f"1. 总.log文件数：{total_files}")
    print(f"2. 初始化失败（Init Failed）：{stats['init_fail']}")
    print(f"3. test× gold× llm×：{stats['test_fail_gold_fail_llm_fail']}")
    print(f"4. test× gold× llm√：{stats['test_fail_gold_fail_llm_success']}")
    print(f"5. test× gold√ llm×：{stats['test_fail_gold_success_llm_fail']}")
    print(f"6. test× gold√ llm√：{stats['test_fail_gold_success_llm_success']}")
    print(f"7. test√ gold× llm×：{stats['test_success_gold_fail_llm_fail']}")
    print(f"8. test√ gold× llm√：{stats['test_success_gold_fail_llm_success']}")
    print(f"9. test√ gold√ llm×：{stats['test_success_gold_success_llm_fail']}")
    print(f"10. test√ gold√ llm√：{stats['test_success_gold_success_llm_success']}")
    print(f"11. 结果含unknown：{stats['unknown']}")

    # 输出三类文件详情
    print("\n" + "=" * 120)
    print(f"【init失败的文件】（共{len(init_fail_files)}个）：")
    if init_fail_files:
        for i, item in enumerate(init_fail_files, 1):
            print(f"{i}. 文件名：{item['filename']}")
            print(f"   {item['env']}")
            print(f"   原因：{item['reason']}\n")
    else:
        print("无init失败的文件")

    print("=" * 120)
    print(f"【gold失败的文件】（共{len(gold_fail_files)}个）：")
    if gold_fail_files:
        for i, item in enumerate(gold_fail_files, 1):
            print(f"{i}. 文件名：{item['filename']}")
            print(f"   {item['env']}")
            print(f"   原因：{item['reason']}\n")
    else:
        print("无gold失败的文件")

    print("=" * 120)
    print(f"【含unknown结果的文件】（共{len(unknown_files)}个）：")
    if unknown_files:
        for i, item in enumerate(unknown_files, 1):
            print(f"{i}. 文件名：{item['filename']}")
            print(f"   {item['env']}")
            print(f"   原因：{item['reason']}\n")
    else:
        print("无含unknown结果的文件")



if __name__ == "__main__":
    folder_path = '/data/GuoXY/gxy/HumanEvo/evaluation/log_Java'  # 替换为实际日志文件夹路径
    process_log_files(folder_path)