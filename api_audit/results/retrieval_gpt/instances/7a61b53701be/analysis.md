# 第 108 条：7a61b53701be

项目 `django/django`；函数 `def database_backwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

RemoveIndexConcurrently 的反向操作调用正向删除接口，恢复索引时应 add_index。只改这一操作片段，保留原事务检查，测试通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/runs/1792808752567779914_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/runs/1792808756263773741_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

反向迁移中调用正向删除操作，状态及动作方向错误。

API：`RemoveIndexConcurrently.database_forwards; SchemaEditor.add_index`。

restore_index_operation_only 退出码0，目标调用1次；原生成失败。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/generated.py)。

- 第 30 行：`self.database_forwards(app_label, schema_editor, from_state, to_state)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[restore_index_operation_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/restore_index_operation_only.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7a61b53701be/runs/1792809185389516207_restore_index_operation_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
