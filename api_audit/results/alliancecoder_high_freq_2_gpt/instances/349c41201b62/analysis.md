# 第74条：349c41201b62

项目 `django/django`；函数 `def db_default_sql(self, field)`。

历史基线 `599f3e2cda50ab084915ffd08edb5ad6cad61415` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

SchemaEditor 没有 query；应为 field.model 构造 Query 再取得编译器。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|66|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/349c41201b62/runs/1792820095259298226_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/349c41201b62/runs/1792820096401550160_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把 SchemaEditor 当成已有 Query 的接收者。

API：`Query.get_compiler`。

default_query_receiver 消除 AttributeError，继续在 SQLite 默认 SQL 参数/括号处理处失败。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`compiler = self.query.get_compiler(connection=self.connection)`

## 其他错误

- 遗漏默认表达式括号和 requires_literal_defaults 分支。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[default_query_receiver](default_query_receiver.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/349c41201b62/runs/1792820754360475758_default_query_receiver/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
