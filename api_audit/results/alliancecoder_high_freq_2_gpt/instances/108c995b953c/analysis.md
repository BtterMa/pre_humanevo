# 第61条：108c995b953c

项目 `django/django`；函数 `def _unique_constraint_name(self, table, columns, quote=True)`。

历史基线 `ce69e34bd646558bb44ea92cecfd98b345a0b3e0` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

IndexName 接受 table、columns、suffix、create_index_name 四个参数，不能另传第五个 quote 函数。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/runs/1792820059542637423_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/runs/1792820061125885656_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

构造器多传参数，未将 quote 逻辑纳入名称回调。

API：`IndexName.__init__`。

indexname_constructor_contract 只修此构造及回调，原测试通过（14次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`return IndexName(table, columns, "_uniq", self._create_index_name, name)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[indexname_constructor_contract](indexname_constructor_contract.py)|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/runs/1792820749258199624_indexname_constructor_contract/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
