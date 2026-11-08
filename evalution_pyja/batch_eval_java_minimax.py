#!/usr/bin/env python3
"""依次评测一个目录中的 Java 生成结果，不再手动修改评测脚本。"""

import argparse
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
from java_eval_runtime import build_java_environment


EVAL_DIR = Path(__file__).resolve().parent
DEFAULT_CONDA = Path('/home/betterman/environments/miniconda3')


def check_environment(args, evaluator):
    """在实际评测用的解释器中检查依赖，不启动 Java 构建或修改 testbed。"""
    for name in ("path_conda", "testbed"):
        if not getattr(args, name).is_dir():
            raise ValueError(f"{name} 目录不存在: {getattr(args, name)}；请通过 --{name} 指定实际路径")
    checks = [
        ("Python 评测依赖", [args.python, str(evaluator), "--help"]),
        ("Conda", [str(args.path_conda / "bin/conda"), "--version"]),
        ("Git", ["git", "--version"]),
    ]
    for label, command in checks:
        try:
            result = subprocess.run(command, cwd=str(EVAL_DIR), capture_output=True,
                                    text=True, timeout=30)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ValueError(f"{label} 无法启动: {exc}") from exc
        if result.returncode:
            raise ValueError(f"{label} 检查失败:\n{result.stdout}{result.stderr}")
        detail = args.python if label == "Python 评测依赖" else result.stdout.strip()
        print(f"[环境] {label}: OK ({detail})", flush=True)
    sdk_init = Path.home() / ".sdkman/bin/sdkman-init.sh"
    if not sdk_init.is_file():
        raise ValueError(f"找不到 Java 构建工具初始化脚本: {sdk_init}")
    print(f"[环境] SDKMAN 初始化脚本: {sdk_init}", flush=True)


def validate_predictions(path, gold_ids):
    seen = set()
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                raise ValueError(f"{path.name}:{line_number}: 存在空行，请删除后再运行")
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path.name}:{line_number}: JSON 格式错误: {exc}") from exc
            if (not isinstance(row, dict)
                    or not isinstance(row.get("instance_id"), str)
                    or not isinstance(row.get("code"), str)):
                raise ValueError(f"{path.name}:{line_number}: 需要字符串 instance_id 和 code 字段")
            instance_id = row["instance_id"]
            if instance_id in seen:
                raise ValueError(f"{path.name}:{line_number}: instance_id 重复: {instance_id}")
            seen.add(instance_id)
    missing = gold_ids - seen
    if missing:
        raise ValueError(f"{path.name}: 缺少 {len(missing)} 个 gold 实例，例如 {sorted(missing)[:5]}")
    return len(seen)


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results_dir", type=Path,
                        default=Path("/home/betterman/projects/gemini_java/java_2"),
                        help="待测 JSONL 目录")
    parser.add_argument("--files", nargs="+", help="仅运行指定文件名（默认全部 *.jsonl）")
    parser.add_argument("--instances_path", type=Path,
                        default=EVAL_DIR / "HumanEvo/Human_Java_test_gold.json")
    parser.add_argument("--log_root", type=Path, default=EVAL_DIR / "log_Java_2",
                        help="日志根目录，每次运行自动创建独立 batch 子目录")
    parser.add_argument("--num_workers", type=int, default=1)
    parser.add_argument("--jvm_heap_mb", type=int, default=1024,
                        help="每个 JVM 的最大 Java 堆，默认 1024 MiB")
    parser.add_argument("--jvm_metaspace_mb", type=int, default=384,
                        help="每个 JVM 的最大 Metaspace，默认 384 MiB")
    parser.add_argument("--jvm_cpus", type=int, default=2,
                        help="每个 JVM 可见的 CPU 数，默认 2")
    parser.add_argument("--path_conda", type=Path, default=DEFAULT_CONDA)
    parser.add_argument("--testbed", type=Path, default=EVAL_DIR / "testbed_java_gold")
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--python", help="评测解释器；默认优先使用 Conda 内的 humanevo 环境，否则使用 base")
    parser.add_argument("--no_verbose", action="store_true", help="不传递 --verbose")
    parser.add_argument("--dry_run", "--dry-run", action="store_true",
                        help="检查输入并预览命令，不创建日志或启动评测")
    parser.add_argument("--check_env", action="store_true",
                        help="检查输入、Python 依赖、Conda 和 Git，不启动评测或创建日志")
    return parser.parse_args()


def main():
    args = parse_args()
    for name in ("results_dir", "instances_path", "log_root", "path_conda", "testbed"):
        setattr(args, name, getattr(args, name).expanduser().resolve())
    if args.python is None:
        humanevo_python = args.path_conda / "envs/humanevo/bin/python"
        args.python = str(humanevo_python if humanevo_python.is_file()
                          else args.path_conda / "bin/python")
    if args.num_workers < 1 or args.timeout <= 0:
        raise ValueError("num_workers 和 timeout 必须为正整数")
    java_env = build_java_environment(heap_mb=args.jvm_heap_mb,
                                      metaspace_mb=args.jvm_metaspace_mb,
                                      cpus=args.jvm_cpus)
    print(f"[资源] worker={args.num_workers}，每个 JVM 堆上限={args.jvm_heap_mb} MiB，"
          f"Metaspace 上限={args.jvm_metaspace_mb} MiB，CPU={args.jvm_cpus}；"
          "Gradle worker=1，关闭并行构建和持久 daemon。", flush=True)
    if not args.results_dir.is_dir():
        raise ValueError(f"待测目录不存在: {args.results_dir}")
    evaluator = EVAL_DIR / "run_eval_java_minimax.py"
    if not evaluator.is_file():
        raise ValueError(f"评测脚本不存在: {evaluator}")
    if args.files:
        files = list(dict.fromkeys((args.results_dir / name).resolve() for name in args.files))
    else:
        files = sorted(args.results_dir.glob("*.jsonl"))
    if not files:
        raise ValueError(f"目录中没有 JSONL 文件: {args.results_dir}")
    if len({path.stem for path in files}) != len(files):
        raise ValueError("待测文件的名称重复，无法分配独立日志目录")
    if args.instances_path.suffix == ".jsonl":
        gold = [json.loads(line) for line in args.instances_path.read_text(encoding="utf-8").splitlines()]
    else:
        gold = json.loads(args.instances_path.read_text(encoding="utf-8"))
    gold_ids = {row["instance_id"] for row in gold}
    if not gold_ids:
        raise ValueError("gold 实例文件为空")
    for path in files:
        count = validate_predictions(path, gold_ids)
        print(f"[检查] {path.name}: {count} 条生成结果，评测其中 {len(gold)} 个 gold 实例", flush=True)

    if not args.dry_run or args.check_env:
        check_environment(args, evaluator)
    if args.check_env:
        print("\n输入与环境启动检查通过，未启动 Java 评测，也未创建日志目录。")
        return 0
    if args.dry_run:
        batch_dir = args.log_root / "batch_PREVIEW"
    else:
        args.log_root.mkdir(parents=True, exist_ok=True)
        batch_dir = Path(tempfile.mkdtemp(prefix="batch_", dir=str(args.log_root)))
    print(f"\n日志目录: {batch_dir}\n文件之间串行执行，每个文件使用 {args.num_workers} 个 worker。", flush=True)
    summary = []
    for index, path in enumerate(files, 1):
        log_dir = batch_dir / path.stem
        command = [args.python, "-u", str(evaluator),
                   "--generated_result", str(path),
                   "--instances_path", str(args.instances_path),
                   "--log_dir", str(log_dir),
                   "--num_workers", str(args.num_workers),
                   "--path_conda", str(args.path_conda),
                   "--testbed", str(args.testbed),
                   "--language", "java", "--timeout", str(args.timeout)]
        if not args.no_verbose:
            command.append("--verbose")
        print(f"\n[{index}/{len(files)}] {path.name}\n{shlex.join(command)}", flush=True)
        if args.dry_run:
            continue
        log_dir.mkdir()
        console_log = log_dir / "console.log"
        record = {"input": str(path), "log_dir": str(log_dir), "command": command,
                  "jvm_limits": {"heap_mb": args.jvm_heap_mb,
                                 "metaspace_mb": args.jvm_metaspace_mb,
                                 "cpus": args.jvm_cpus}}
        print(f"详细输出: {console_log}", flush=True)
        try:
            with console_log.open("w", encoding="utf-8") as output:
                completed = subprocess.run(command, cwd=str(EVAL_DIR),
                                           stdout=output, stderr=subprocess.STDOUT, env=java_env)
            record.update(status="completed" if completed.returncode == 0 else "failed",
                          returncode=completed.returncode)
        except KeyboardInterrupt:
            record.update(status="interrupted", returncode=130)
        except OSError as exc:
            record.update(status="failed", returncode=1, error=str(exc))
        summary.append(record)
        (batch_dir / "summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[{record['status']}] {path.name}，进程退出码 {record['returncode']}", flush=True)
        if record["status"] == "interrupted":
            return 130
    if args.dry_run:
        print("\n预览完成，未启动 Java 评测，也未创建日志目录。")
        return 0
    print(f"\n执行记录: {batch_dir / 'summary.json'}")
    print("completed 仅表示评测进程正常结束；Java 测试是否通过请查看各实例日志。")
    return int(any(row["returncode"] != 0 for row in summary))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"错误: {exc}", file=sys.stderr)
        sys.exit(1)
