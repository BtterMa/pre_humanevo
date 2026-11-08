# 第70条：eb624dbe56eb

项目 `django/django`；函数 `def process_rhs(self, qn, connection)`。

历史基线 `28e769dfe6a65bf604f5adc6a650ab47ba6b3bef` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

表达式分支把 Replace 的文本参数当成字段引用，没有用 Value 包装或给 CharField 输出类型。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/runs/1792820086551156669_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/runs/1792820088368070339_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

参数没有遵守项目表达式接口的字面量/字段引用契约。

API：`Replace`。

uuid_replace_arguments 消除表达式分支错误，直接值仍失败；uuid_direct_and_expression 再修直接值处理后全部通过（17次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`self.rhs = Replace(self.rhs, '-', '')`

## 其他错误

- 把直接 RHS 字符串逐字符变成 list，不能保持原查询值。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[uuid_replace_arguments](uuid_replace_arguments.py)|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/runs/1792820751020225139_uuid_replace_arguments/test.log)|
|[uuid_direct_and_expression](uuid_direct_and_expression.py)|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/runs/1792820753091300635_uuid_direct_and_expression/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
