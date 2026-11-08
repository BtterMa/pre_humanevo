# Java 批量评测

`batch_eval_java_minimax.py` 默认依次评测
`/home/betterman/projects/gemini_java/java_2` 下全部 `*.jsonl`，目前共 6 个文件。
每个文件都使用原来的 `run_eval_java_minimax.py` 评测流程和 gold 实例集。
生成结果有 200 条，gold 中有 143 个实例，因此每份结果实际评测 143 个实例。

## 运行

直接使用系统 `python3` 启动即可；脚本默认使用迁移后的 `humanevo` 环境执行评测：

```bash
cd /home/betterman/projects/evaluation_gxy/evaluation

# 检查所有输入和评测启动环境（不启动测试）
python3 batch_eval_java_minimax.py --check_env

# 先检查所有输入，预览命令（不启动测试）
python3 batch_eval_java_minimax.py --dry_run

# 正式执行全部文件
python3 batch_eval_java_minimax.py
```

默认使用 `--num_workers 1`、`--timeout 1800`、
`--path_conda /home/betterman/environments/miniconda3`、`--testbed ./testbed_java_gold`、
`--instances_path ./HumanEvo/Human_Java_test_gold.json`、`--language java`、`--verbose`。
脚本固定使用评测目录作为工作目录，从其他目录通过绝对路径调用也可以。
默认优先使用 `--path_conda` 下的 `envs/humanevo/bin/python`，不存在时使用该 Conda 的
`bin/python`；可用 `--python /实际环境/bin/python` 指定其他解释器。

Conda 已迁移到 `/home/betterman/environments/miniconda3`。为兼容安装文件中残留的旧绝对路径，
已创建 `/home/betterman/miniconda3 -> /home/betterman/environments/miniconda3` 软链接；实际文件仍在新目录中。
系统 Python 缺少部分评测依赖，因此脚本不会默认使用系统解释器执行评测。
正式运行前会检查所选 Python 能否加载评测器，以及 Conda、Git 和 SDKMAN 初始化脚本是否可用。
`--check_env` 单独执行这些检查；`--dry_run` 只检查输入和预览命令。
两者均不会运行 Maven/Gradle 全量构建，不能保证每个仓库的构建和测试全部通过。

只运行部分文件时用文件名，括号需要加引号：

```bash
python3 batch_eval_java_minimax.py \
  --files api_only_api_feedback.jsonl 'gen_top20_api_feedback(1).jsonl'
```

覆盖参数示例：

```bash
python3 batch_eval_java_minimax.py \
  --results_dir /home/betterman/projects/gemini_java/java_2 \
  --log_root ./log_Java_2 \
  --num_workers 1 \
  --jvm_heap_mb 1024 \
  --jvm_metaspace_mb 384 \
  --jvm_cpus 2 \
  --timeout 1800 \
  --path_conda /home/betterman/environments/miniconda3
```

后台执行：

```bash
nohup python3 -u batch_eval_java_minimax.py > batch_java.out 2>&1 &
tail -f batch_java.out
```

## 内存控制和超时清理

默认每个 JVM 的最大堆为 1024 MiB、最大 Metaspace 为 384 MiB、可见 CPU 数为 2。
通过 `_JAVA_OPTIONS` 同时约束 Maven、Gradle 以及它们创建的测试 JVM，
覆盖项目中显式设置的更大堆参数。Maven 和 Gradle 启动参数也会设置相同的堆上限。
Gradle 限制为 1 个 worker，关闭并行构建和持久 daemon。
Gradle 为匹配 JVM 参数仍可能启动一次性构建进程，该进程也受内存设置约束。
堆和 Metaspace 上限不是进程总内存上限；线程栈、直接内存等仍会占用额外内存。

Java 安装和测试命令通过 `java_eval_runtime.py` 在独立进程组中运行。
超时时先向整个进程组发送 SIGTERM，等待 2 秒后向剩余进程发送 SIGKILL，
并将已捕获的输出和超时标记写入实例日志。
正常结束时也清理残留的同组后台进程，避免跨实例累积。

本次 OOM 后继续执行剩余 5 份结果的命令如下。第一份不会重跑，
第二份从头运行（之前完成的 15 个实例也会重跑）。每次运行创建新日志目录，旧结果保留。

```bash
cd /home/betterman/projects/evaluation_gxy/evaluation
python3 batch_eval_java_minimax.py --check_env

nohup python3 -u batch_eval_java_minimax.py \
  --num_workers 1 \
  --jvm_heap_mb 1024 \
  --jvm_metaspace_mb 384 \
  --jvm_cpus 2 \
  --files \
  api_target_api_feedback.jsonl \
  'gen_top10_api_feedback(1).jsonl' \
  'gen_top20_api_feedback(1).jsonl' \
  'gen_top30_api_feedback(1).jsonl' \
  target_similar_api_feedback.jsonl \
  > batch_java_limited.out 2>&1 &

tail -f batch_java_limited.out
```

`nohup` 可以在终端断开后继续运行；WSL 关闭、系统重启或 OOM 仍会终止进程。
原有资源控制修改前的文件备份为 `*.pre_resource_limits.bak`。
检查进程组清理逻辑可运行：

```bash
/home/betterman/environments/miniconda3/envs/humanevo/bin/python -m unittest -v test_java_eval_runtime
```

## 日志

每次运行自动创建独立的 `log_Java_2/batch_<随机后缀>/`，避免覆盖之前的结果。
每个输入对应一个子目录，例如：

```text
log_Java_2/batch_xxxxxxxx/
├── api_only_api_feedback/
│   ├── console.log
│   └── <instance_id>.log
├── gen_top20_api_feedback(1)/
│   ├── console.log
│   └── <instance_id>.log
└── summary.json
```

终端显示每个文件的开始/结束状态；详细评测输出保存在该文件的 `console.log`。
可另开终端使用 `tail -f '完整路径/console.log'` 查看实时输出。
`summary.json` 每完成一个文件就更新，记录输入、命令、日志目录和进程退出码。
单个评测进程退出失败时继续执行下一个文件，整批最终返回非零退出码。
按 Ctrl+C 中断时停止批量循环并记录 interrupted 状态。

`completed` 表示 Python 评测进程正常结束，不代表所有 Java 测试通过。
原评测器会捕获单个测试步骤的失败，因此具体测试结果仍以实例日志为准。
再次运行会重新评测；需要接着运行剩余文件时使用 `--files` 明确指定。

## 原评测器的修改

原文件备份为 `run_eval_java_minimax.py.bak`。
新增 `--generated_result` 参数，并传递到评测 worker，代替手动修改代码里的路径。
不传时仍使用原来的默认路径。
同时移除嵌套进程池，避免 `daemonic processes are not allowed to have children`；
同一仓库/版本的实例交给同一个 worker，避免并行重置和修改同一测试仓库。
各结果文件串行评测；请勿同时启动多批评测并共用同一个 testbed。

也可以单独运行一个文件（提前创建日志目录）：

```bash
mkdir -p ./log_single_api_target
/home/betterman/environments/miniconda3/envs/humanevo/bin/python run_eval_java_minimax.py \
  --generated_result /home/betterman/projects/gemini_java/java_2/api_target_api_feedback.jsonl \
  --instances_path ./HumanEvo/Human_Java_test_gold.json \
  --log_dir ./log_single_api_target \
  --num_workers 1 \
  --path_conda /home/betterman/environments/miniconda3 \
  --testbed ./testbed_java_gold \
  --language java \
  --timeout 1800 \
  --verbose
```
