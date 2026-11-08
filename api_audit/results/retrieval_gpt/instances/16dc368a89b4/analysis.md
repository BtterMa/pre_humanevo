# 第 17 条：16dc368a89b4

项目 `django/django`；函数 `def as_sqlite(self, compiler, connection, **extra_context)`。

历史基线 `4bb27c87194729c0a3d8b41f1af7012afc5f2a15`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在合法的混合 FloatField/DurationField 运算中读取整体 output_field 触发 FieldError；应按操作数类型验证。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/batch_gold.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在合法的混合 FloatField/DurationField 运算中读取整体 output_field 触发 FieldError；应按操作数类型验证。

API：`Expression.output_field`。

仅替换类型检查块、保留 super().as_sql 后，相同项目测试通过；见 batch_operand_type_guard.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/generated.py)。

- 第 3 行：`if self.output_field.get_internal_type() == 'DurationField':`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[operand_type_guard](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/operand_type_guard.py)|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16dc368a89b4/batch_operand_type_guard.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
