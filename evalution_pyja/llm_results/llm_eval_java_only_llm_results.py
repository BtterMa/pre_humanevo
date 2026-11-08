#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统计指定目录下所有 .log 文件中最后一行为 ">>>>> All Tests Passed" 的数量
"""

import os
import glob
import argparse


def count_all_tests_passed(log_dir):
    log_files = sorted(glob.glob(os.path.join(log_dir, "*.log")))
    total = len(log_files)
    passed = 0
    failed_instances = []
    other_status = {}

    for log_file in log_files:
        instance_id = os.path.basename(log_file)[:-4]
        with open(log_file, 'r', encoding='utf-8', errors='replace') as f:
            lines = f.readlines()

        if not lines:
            failed_instances.append((instance_id, "空文件"))
            continue

        last_line = lines[-1].strip()

        if last_line == ">>>>> All Tests Passed":
            passed += 1
        elif last_line == ">>>>> Some Tests Failed":
            failed_instances.append((instance_id, "Some Tests Failed"))
        else:
            # 统计其他状态的分布
            other_status[last_line] = other_status.get(last_line, 0) + 1
            failed_instances.append((instance_id, last_line[:100]))

    return total, passed, failed_instances, other_status


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("log_dir", help="Path to log directory")
    args = parser.parse_args()

    if not os.path.exists(args.log_dir):
        print(f"错误：目录不存在: {args.log_dir}")
        return

    total, passed, failed_instances, other_status = count_all_tests_passed(args.log_dir)

    print(f"目录: {args.log_dir}")
    print(f"{'='*60}")
    print(f"总实例数: {total}")
    print(f"  Tests Passed (>>>>> All Tests Passed): {passed}")
    print(f"  Tests Failed (>>>>> Some Tests Failed): {sum(1 for _, s in failed_instances if s == 'Some Tests Failed')}")
    print(f"  其他状态: {len(failed_instances) - sum(1 for _, s in failed_instances if s == 'Some Tests Failed')}")
    print(f"通过率: {passed/total*100:.1f}%" if total > 0 else "")
    print(f"{'='*60}")

    # 打印其他状态的分布
    if other_status:
        print(f"\n其他状态分布:")
        for status, count in sorted(other_status.items(), key=lambda x: -x[1]):
            print(f"  [{count}] {status[:80]}")

    # 打印未通过实例
    non_passed = [(id, s) for id, s in failed_instances if s != "Some Tests Failed" and s != "空文件"]
    if non_passed:
        print(f"\n未通过实例详情（非标准失败，共 {len(non_passed)} 个）:")
        for i, (instance_id, status) in enumerate(non_passed[:20], 1):
            print(f"  {i}. {instance_id}: {status[:100]}")
        if len(non_passed) > 20:
            print(f"  ... 还有 {len(non_passed) - 20} 个未显示")


if __name__ == "__main__":
    main()