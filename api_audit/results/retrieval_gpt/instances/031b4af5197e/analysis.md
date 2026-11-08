# 第 3 条：031b4af5197e

项目 `django/django`；函数 `def check_database_version_supported(self)`。

历史基线 `737542390af27616d93f86cd418e2d7f3e874b27`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工读取 SQLite 驱动绕过后端版本接口，排除名称错误后仍忽略模拟版本。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/031b4af5197e/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/031b4af5197e/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工读取 SQLite 驱动绕过后端版本接口，排除名称错误后仍忽略模拟版本。

API：`DatabaseWrapper.get_database_version`。

历史2测试与 scope_only/API修复对照见 execution.json、scope_only.log、api_fixed.log；批量原始失败见 batch_execution.json。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/031b4af5197e/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/031b4af5197e/generated.py)。

- 第 3 行：`if Database.sqlite_version_info < (3, 9, 0):`
- 第 5 行：`"SQLite 3.9.0 or later is required (found %s)." % Database.sqlite_version`

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
