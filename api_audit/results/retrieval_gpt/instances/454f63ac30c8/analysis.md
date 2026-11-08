# 第 56 条：454f63ac30c8

项目 `django/django`；函数 `def _resolve_output_field(self)`。

历史基线 `61d5e57353bb811df7b5457a1856baee31299429`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

输出字段解析方法反过来读取自身 output_field 缓存属性，递归调用解析方法直到 RecursionError。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_gold.log)|
|generated|1|240|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

输出字段解析方法反过来读取自身 output_field 缓存属性，递归调用解析方法直到 RecursionError。

API：`Expression.output_field / _resolve_output_field`。

只把返回表达式改为 source expression.output_field 后，相同9项项目测试通过；见 batch_source_output_field_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/generated.py)。

- 第 3 行：`return getattr(self, "output_field", None)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[source_output_field_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/source_output_field_only.py)|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source_output_field_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
