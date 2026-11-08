import os


def get_marker_lines(file_path):
    """辅助函数：提取日志中所有以'>>>>>'开头的行，按出现顺序返回"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            return [line.strip() for line in f if line.strip().startswith('>>>>>')]
    except Exception as e:
        return [f"读取错误：{str(e)}"]


def get_virtual_env_info(file_path):
    """提取日志文件第四行（索引3）中'Virtual Env'后的信息"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            lines = [line.rstrip('\n').strip() for line in f.readlines()]  # 读取所有行，保留原始顺序
        if len(lines) >= 4:  # 确保至少有4行（索引0-3）
            fourth_line = lines[3]  # 第四行
            # 提取"Virtual Env"后面的内容（假设格式为"xxxVirtual Env: <信息>"）
            if "Virtual Env" in fourth_line:
                # 分割并取后面的部分，去除前后空格
                env_info = fourth_line.split("Virtual Env:", 1)[-1].strip()
                return f"Virtual Env: {env_info}"
            else:
                return f"第四行不含'Virtual Env'（内容：{fourth_line[:50]}...）"  # 截取前50字符避免过长
        else:
            return f"文件行数不足4行（实际行数：{len(lines)}）"
    except Exception as e:
        return f"读取第四行失败：{str(e)}"


def get_test_patch_result(marker_lines):
    """获取test patch结果：第3个'>>>>>'行（索引2）"""
    if len(marker_lines) >= 3:
        line = marker_lines[2]
        if line == ">>>>> Some Tests Failed":
            return ("fail", line)
        elif line == ">>>>> All Tests Passed":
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
        elif line == ">>>>> All Tests Passed":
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
        elif line == ">>>>> All Tests Passed":
            return ("success", line)
        else:
            return ("unknown", f"非预期结果：{line}")
    else:
        return ("unknown", f"不足6个标记行（实际：{len(marker_lines)}）")


def process_log_files(folder_path):
    """处理log文件：提取三种patch结果，统计组合，并输出gold fail的文件及Virtual Env信息"""
    if not os.path.exists(folder_path):
        print(f"错误：文件夹 '{folder_path}' 不存在！")
        return
    if not os.path.isdir(folder_path):
        print(f"错误：'{folder_path}' 不是一个文件夹！")
        return

    # 获取所有.log文件
    log_files = [f for f in os.listdir(folder_path) if f.endswith('.log')]
    total_files = len(log_files)

    if total_files == 0:
        print(f"文件夹 '{folder_path}' 中没有找到.log文件！")
        return

    # 统计8种确定组合和1种unknown组合
    stats = {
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

    # 存储每个文件的详细结果，以及gold fail的文件信息（文件名+Virtual Env信息）
    file_results = []
    gold_fail_info = []  # 元素为元组：(文件名, Virtual Env信息)
    unknown_files = []   # 存储unknown的文件名和详细信息

    print(f"共找到 {total_files} 个.log文件，开始处理：\n")

    for log_file in log_files:
        file_path = os.path.join(folder_path, log_file)
        marker_lines = get_marker_lines(file_path)

        # 获取三种结果
        test_result, test_details = get_test_patch_result(marker_lines)
        gold_result, gold_details = get_gold_patch_result(marker_lines)
        llm_result, llm_details = get_llm_patch_result(marker_lines)

        # 记录结果，若gold为fail则收集文件名和Virtual Env信息
        file_results.append({
            "file": log_file,
            "test": (test_result, test_details),
            "gold": (gold_result, gold_details),
            "llm": (llm_result, llm_details)
        })
        
        if gold_result == "fail":
            # 提取该文件的第四行Virtual Env信息
            env_info = get_virtual_env_info(file_path)
            gold_fail_info.append((log_file, env_info))
            
        # 如果任何结果为unknown，记录到unknown_files
        if "unknown" in (test_result, gold_result, llm_result):
            env_info = get_virtual_env_info(file_path)
            unknown_details = {
                "file": log_file,
                "test": (test_result, test_details),
                "gold": (gold_result, gold_details),
                "llm": (llm_result, llm_details),
                "virtual_env": env_info
            }
            unknown_files.append(unknown_details)

        # 打印当前文件结果
        print(f"文件：{log_file}")
        print(f"  Test patch结果：{test_result}（详情：{test_details}）")
        print(f"  Gold patch结果：{gold_result}（详情：{gold_details}）")
        print(f"  LLM patch结果：{llm_result}（详情：{llm_details}）\n")

    # 统计组合
    for res in file_results:
        test = res["test"][0]
        gold = res["gold"][0]
        llm = res["llm"][0]

        if "unknown" in (test, gold, llm):
            stats["unknown"] += 1
        else:
            key = f"test_{test}_gold_{gold}_llm_{llm}"
            stats[key] += 1

    # 输出统计总结
    print("=" * 100)
    print("统计总结：")
    print(f"1. 总.log文件数：{total_files}")
    print(f"2. test× gold× llm×：{stats['test_fail_gold_fail_llm_fail']}")
    print(f"3. test× gold× llm√：{stats['test_fail_gold_fail_llm_success']}")
    print(f"4. test× gold√ llm×：{stats['test_fail_gold_success_llm_fail']}")
    print(f"5. test× gold√ llm√：{stats['test_fail_gold_success_llm_success']}")
    print(f"6. test√ gold× llm×：{stats['test_success_gold_fail_llm_fail']}")
    print(f"7. test√ gold× llm√：{stats['test_success_gold_fail_llm_success']}")
    print(f"8. test√ gold√ llm×：{stats['test_success_gold_success_llm_fail']}")
    print(f"9. test√ gold√ llm√：{stats['test_success_gold_success_llm_success']}")
    print(f"10. 结果含unknown：{stats['unknown']}")

    # 输出gold patch结果为fail的文件列表及Virtual Env信息
    print("\n" + "=" * 100)
    print(f"gold patch结果为'fail'的文件列表及Virtual Env信息（共{len(gold_fail_info)}个）：")
    if gold_fail_info:
        for i, (filename, env_info) in enumerate(gold_fail_info, 1):
            print(f"  {i}. 文件名：{filename}")
            print(f"     {env_info}\n")  # 显示第四行的Virtual Env信息
    else:
        print("  无符合条件的文件（所有gold patch结果均为success或unknown）")
        
    # 输出unknown的文件列表及详细信息
    print("\n" + "=" * 100)
    print(f"结果含'unknown'的文件列表及详细信息（共{len(unknown_files)}个）：")
    if unknown_files:
        for i, unknown_details in enumerate(unknown_files, 1):
            print(f"  {i}. 文件名：{unknown_details['file']}")
            print(f"     Virtual Env: {unknown_details['virtual_env']}")
            print(f"     Test patch结果：{unknown_details['test'][0]}（详情：{unknown_details['test'][1]}）")
            print(f"     Gold patch结果：{unknown_details['gold'][0]}（详情：{unknown_details['gold'][1]}）")
            print(f"     LLM patch结果：{unknown_details['llm'][0]}（详情：{unknown_details['llm'][1]}）\n")
    else:
        print("  无unknown结果的文件")


if __name__ == "__main__":
    folder_path = '/data/GuoXY/gxy/HumanEvo/evaluation/log'  # 替换为实际日志文件夹路径
    process_log_files(folder_path)