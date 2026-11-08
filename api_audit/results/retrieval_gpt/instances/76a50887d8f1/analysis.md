# 第 104 条：76a50887d8f1

项目 `django/django`；函数 `def database_forwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工事务保护代替已有项目校验，遗漏操作名及 atomic=False 的诊断要求。仅将保护片段改用接口，原 atomic 测试即通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/runs/1792808752124197047_gold/test.log)|
|generated|1|976|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/runs/1792808756279508025_generated/test.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工事务校验不满足项目诊断契约。

API：`NotInTransactionMixin._ensure_not_in_transaction`。

同一 test_requires_atomic_false：gold0/generated1/transaction_guard_api_only0，均目标调用1次。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/generated.py)。

- 第 2 行：`if schema_editor.connection.in_atomic_block:`
- 第 3 行：`raise NotSupportedError(`

## 其他错误

- operation=self 后调用 database_forwards 的自递归是未被此原测试执行的潜在错误，不计已观察问题。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/runs/1792809185386744201_gold/test.log)|
|[generated](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/generated.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/runs/1792809188586737967_generated/test.log)|
|[transaction_guard_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/transaction_guard_api_only.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/76a50887d8f1/runs/1792809189315289767_transaction_guard_api_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
