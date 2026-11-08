# 第 31 条：2fca346db656

项目 `django/django`；函数 `def prepare_join_on_clause(self, lhs_table, lhs_field, rhs_table, rhs_field)`。

历史基线 `594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

quote_name 要求字段名字符串，实际传入 Field 对象；改为 .column 后该 AttributeError 消失，但返回字符串而非表达式继续导致 as_sql 错误。尚未完成整个函数归因。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/runs/1792808740821432421_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/runs/1792808749526289856_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

将 Field 对象当作标识符字符串传给 quote_name。

API：`DatabaseOperations.quote_name`。

quoted_field_arguments_only：原 quote_name/startswith 错误消失，变为 str.as_sql；原测试未通过，不能把全部函数数量定为1。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/generated.py)。

- 第 3 行：`lhs_expr = f"{self.quote_name(lhs_table)}.{self.quote_name(lhs_field)}"`
- 第 4 行：`rhs_expr = f"{self.quote_name(rhs_table)}.{self.quote_name(rhs_field)}"`

## 其他错误

- 错误返回 SQL 字符串、冗余 introspection 路径尚未完整隔离。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[quoted_field_arguments_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/quoted_field_arguments_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2fca346db656/runs/1792809185389128857_quoted_field_arguments_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
