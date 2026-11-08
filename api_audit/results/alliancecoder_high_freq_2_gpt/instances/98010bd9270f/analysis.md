# 第47条：98010bd9270f

项目 `django/django`；函数 `def _column_generated_sql(self, field)`。

历史基线 `cafe7266ee69f7e017ddbc0d440084ace559b04b` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

GeneratedField.generated_sql 要求一个 connection 参数；生成函数把 SchemaEditor 和 field 作为两个参数。只修调用后进入缺失 GENERATED ALWAYS SQL 包装的普通错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|25|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820024657813830_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820025981497045_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

参数个数和接收连接类型错误。

API：`GeneratedField.generated_sql`。

generated_sql_call_only 消除原 TypeError；generated_sql_call_and_clause 补齐 SQL 片段包装后通过（25次调用）。前两个带 argument 名称的实验误改了函数签名，已弃用，不作证据。

[历史 API 定义与可用性](contract_evidence.json)。

- 第1行：`def _column_generated_sql(self, field):`
- 第5行：`return generated_sql(self, field)`

## 其他错误

- 缺少 SQL 生成列包装和持久化/参数插值。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[generated_sql_argument](generated_sql_argument.py)（无效语法实验，不作修复证据）|1|0|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820222402732961_generated_sql_argument/test.log)|
|[generated_sql_and_wrapper](generated_sql_and_wrapper.py)（无效语法实验，不作修复证据）|1|0|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820223466433379_generated_sql_and_wrapper/test.log)|
|[generated_sql_call_only](generated_sql_call_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820381464862999_generated_sql_call_only/test.log)|
|[generated_sql_call_and_clause](generated_sql_call_and_clause.py)|0|25|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/98010bd9270f/runs/1792820382706656855_generated_sql_call_and_clause/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
