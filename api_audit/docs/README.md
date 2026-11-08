> 本文件是整理前的说明归档；当前文件位置与执行入口请看 [根目录说明](../README.md)。

# 200 条生成函数的 API 审计

本次范围依据 [dudit_task.md](../inputs/dudit_task.md)，覆盖输入文件全部 200 条记录。已逐条还原和尝试测试，并保留未覆盖、待确认及环境阻塞；不是所有函数都已获得穷尽数量。

- [report.md](../results/retrieval_gpt/report.md)：总体结果、典型案例、统计分母及局限。
- [summary.csv](../results/retrieval_gpt/summary.csv)：按输入行号排列的200条结果；未知主计数为 `null`。
- [progress.json](../results/retrieval_gpt/progress.json)：状态、已确认下限和待确认位置。
- 每个 `instance_id/analysis.md`：中文解释、生成代码位置、API 历史定义、测试与局部修复日志。
- [integrity.json](../results/retrieval_gpt/integrity.json)：输入未改动、200个目标模块已恢复参考实现、证据路径检查。
- [environment_manifest](../results/retrieval_gpt/environment_manifest/manifest.json)：解释器及依赖版本。

`api_misuse_count/api_clone_count` 是本次已执行失败的完整归因计数；`confirmed_api_*_lower_bound` 是目前可证明的下限。主计数为 null 时，不能用下限代替完整数量，也不能按零处理。通过项不证明不存在潜在缺陷。

## 在已保存环境中复现

在本目录运行，例如重新执行第3条的参考/生成对照：

```bash
python3 batch_audit.py evaluate --start 3 --end 3 --force
```

脚本自动读取每条 batch_meta.json，使用相应隔离解释器和真实项目测试框架，只替换目标函数并保留上下文，最后恢复参考模块。新结果保存至各实例 runs/ 中独立时间戳目录。标准输出为执行状态；退出码、测试结果、目标调用数和准确命令见 batch_execution.json。

局部实验代码保存在各实例的 `<stage>.py`，准确阶段名见 controls.json。可在本目录重跑已保存阶段，例如：

```bash
python3 - <<'PY'
import json
from batch_audit import ROOT, launch
ident = '031b4af5197e'
meta = json.loads((ROOT / ident / 'batch_meta.json').read_text())
print(launch(meta, 'gold'))
PY
```

执行重跑不会自动推断新的 API 标签。先核对历史契约和失败因果，再更新逐项结论；不要只根据 pass/fail 机械改计数。collect_results.py 会写中间快照，最终材料用 finalize_audit.py 重新汇总并核验。

## PostgreSQL 后端测试

本次使用独立 PostgreSQL16.15，只监听本目录 Unix socket，不开放 TCP。服务已在审计结束时停止，数据和测试数据库配置保留。需要重跑使用 `_audit_pg_settings` 的实例时，在本目录启动：

```bash
_postgres/root/usr/lib/postgresql/16/bin/pg_ctl -D "$PWD/_postgres/data" -l "$PWD/_postgres/server.log" -o "-k $PWD/_postgres/socket -p 55432 -c listen_addresses='' -c max_connections=32" -w start
```

完成后停止：

```bash
_postgres/root/usr/lib/postgresql/16/bin/pg_ctl -D "$PWD/_postgres/data" -m fast -w stop
```

数据库名随 HE_AUDIT_INSTANCE 设置；batch_audit.py 自动提供此变量。没有配置 Oracle/MySQL/PostGIS/Redis 等服务的实例保留覆盖限制。

## 证据约定

- 精确历史源码：base_commit 加 task.json 中 test_patch、patch，归档及 SHA256 见 batch_meta.json。
- 只在本目录隔离副本中替换目标函数；原始生成 JSONL、HumanEvo 元数据和既有评测器未修改。
- 完整日志以 batch_execution.json、controls.json、annotation.json 中的准确路径为准。batch_*.log 是便于查看的最新阶段别名，可能在后续重跑时变化。
- 早期记录的窄测试日志已指向 before_broad 快照；新执行使用不可变 runs/ 路径。早期 broad_execution.json 是辅助拓展尝试，未被提升为有效对照的结果不用于确认 API 缺陷。
- [first_case_guide.previous.md](first_case_guide.previous.md) 和个别早期 README 是以前“发现第一例即停止”阶段的历史说明；本次统计以 report.md、summary.csv、annotation.json 为准。
