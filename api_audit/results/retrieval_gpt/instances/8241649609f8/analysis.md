# 第 117 条：8241649609f8

项目 `django/django`；函数 `def __xor__(self, other)`。

历史基线 `795da6306a048b18c0158496b0d49e8e4f197a32`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `2`，克隆计数 `0`。

两个独立API问题：组合查询前置条件，以及错误的操作数检查接口。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/batch_gold.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

对已切片的 Query 调用 combine，违反可过滤查询前置条件，导致异常或错误结果。

API：`Query.combine`。

slice_preconditions_only 修正切片归一化后只剩组合查询操作检查失败。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/generated.py)。

- 第 3 行：`self._not_support_combined_queries("xor")`
- 第 13 行：`combined.query.combine(other.query, sql.XOR)`
### 2. api_misuse / confirmed

使用检查当前查询的辅助API替代运算符两侧检查，漏检右侧 union/difference/intersection 查询。

API：`QuerySet._check_operator_queryset / _not_support_combined_queries`。

slice_and_operator_guard 再替换一处检查API后，相同24项项目测试通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/generated.py)。

- 第 3 行：`self._not_support_combined_queries("xor")`
- 第 13 行：`combined.query.combine(other.query, sql.XOR)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[slice_preconditions_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/slice_preconditions_only.py)|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/batch_slice_preconditions_only.log)|
|[slice_and_operator_guard](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/slice_and_operator_guard.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8241649609f8/batch_slice_and_operator_guard.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
