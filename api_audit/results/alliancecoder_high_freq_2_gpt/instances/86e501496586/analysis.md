# 第33条：86e501496586

项目 `django/django`；函数 `def get_refs(self)`。

历史基线 `321ecb40f4da842926e1bc07e11df4aabe53ca4b` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

Count/Avg 的子表达式应通过 get_source_expressions 获取，不能假设有 expressions 属性。只换访问方式即通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/runs/1792819981962623061_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/runs/1792819982966074397_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

违反多态表达式的子节点访问协议。

API：`Expression.get_source_expressions`。

expression_children_api：原3次目标调用所在测试通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`for expr in self.expressions:`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[expression_children_api](expression_children_api.py)|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/runs/1792820211520518930_expression_children_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
