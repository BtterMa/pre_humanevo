# 第 188 条：eb624dbe56eb

项目 `django/django`；函数 `def process_rhs(self, qn, connection)`。

历史基线 `28e769dfe6a65bf604f5adc6a650ab47ba6b3bef`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

将直接字符串/UUID值当表达式传给 Replace，并未明确输出字段，导致错误字段引用或混合字段推断。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/batch_gold.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

将直接字符串/UUID值当表达式传给 Replace，并未明确输出字段，导致错误字段引用或混合字段推断。

API：`django.db.models.functions.Replace`。

只修正 Replace 的 Value 包装及 output_field 参数，相同项目测试通过；见 replace_argument_contract_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/generated.py)。

- 第 4 行：`self.rhs = Replace(self.rhs, Value('-'), Value(''))`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[replace_argument_contract_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/replace_argument_contract_only.py)|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb624dbe56eb/batch_replace_argument_contract_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
