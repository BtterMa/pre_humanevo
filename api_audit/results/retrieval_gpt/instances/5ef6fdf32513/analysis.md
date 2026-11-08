# 第 76 条：5ef6fdf32513

项目 `django/django`；函数 `def _get_index_expressions(self, model, schema_editor)`。

历史基线 `19ce1d493ae7cbc1e704d338077b1f5f5e5769c9`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

调用 resolve_expression 时从 Manager.query 取 Query，但 Manager 不提供 query，表达式在调用前即失败。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|29|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/batch_gold.log)|
|generated|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

调用 resolve_expression 时从 Manager.query 取 Query，但 Manager 不提供 query，表达式在调用前即失败。

API：`Expression.resolve_expression(Query)`。

局部替换为 Query(model,alias_cols=False) 后继续暴露错误返回类型问题，完整失败归因仍未完成；见 batch_query_argument_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/generated.py)。

- 第 10 行：`if hasattr(expression, "resolve_expression"):`
- 第 11 行：`resolved.append(expression.resolve_expression(model._meta.default_manager.query))`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[query_argument_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/query_argument_only.py)|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5ef6fdf32513/batch_query_argument_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
