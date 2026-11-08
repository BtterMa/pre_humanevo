# 第 36 条：349c41201b62

项目 `django/django`；函数 `def db_default_sql(self, field)`。

历史基线 `599f3e2cda50ab084915ffd08edb5ad6cad61415`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

SchemaEditor 没有 query_class，生成函数调用了不存在的查询构造接口。改为 Query 后进入 SQL 默认值处理，剩余括号与字面量处理仍需补齐。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|66|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

错误接收者/不存在的 self.query_class 构造接口。

API：`Query; BaseDatabaseSchemaEditor`。

query_constructor_only 消除 AttributeError；query_and_default_sql 在此基础补齐 SQL 格式，退出码0，目标调用66次。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/generated.py)。

- 第 7 行：`query = self.query_class(model=field.model)`

## 其他错误

- 默认表达式括号和 requires_literal_defaults 分支遗漏。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[query_constructor_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/query_constructor_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/runs/1792808568693137237_query_constructor_only/test.log)|
|[query_and_default_sql](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/query_and_default_sql.py)|0|66|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/349c41201b62/runs/1792808569699755486_query_and_default_sql/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
