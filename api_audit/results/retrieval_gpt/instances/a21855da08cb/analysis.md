# 第 140 条：a21855da08cb

项目 `django/django`；函数 `def constraint_sql(self, model, schema_editor)`。

历史基线 `cf79f92abee2ff5fd4fdcc1a124129a9773805b8`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

schema_editor 没有 _constraint_sql。生成函数唯一实际操作就是调用不存在的接口；改为历史接口提供的表达式与条件构造流程后通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/runs/1792808759865480541_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/runs/1792808762756073187_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

错误接收者/不存在的 schema_editor._constraint_sql。

API：`ExclusionConstraint._get_expression_sql / _get_condition_sql; SchemaEditor`。

supported_constraint_apis 退出码0、目标调用3次。原函数只有一个调用，替换因此涉及整个短函数；确认还依据真实接收者定义和原 AttributeError，不仅依据整函数替换通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/generated.py)。

- 第 5 行：`return schema_editor._constraint_sql(self, model)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[supported_constraint_apis](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/supported_constraint_apis.py)|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a21855da08cb/runs/1792809188628899321_supported_constraint_apis/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
