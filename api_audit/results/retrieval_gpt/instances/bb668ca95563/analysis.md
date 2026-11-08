# 第 155 条：bb668ca95563

项目 `sympy/sympy`；函数 `def _eval_rewrite_as_Union(self, *sets)`。

历史基线 `e9f44d0b4497650df2f2f62c39fd1ebc940456fc`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

用原集合类型 type(s)(i) 构造标签集合，Interval 等类型并不接受单个标签整数。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

用原集合类型 type(s)(i) 构造标签集合，Interval 等类型并不接受单个标签整数。

API：`Interval.__new__ / FiniteSet`。

排除 sumsets 未定义后出现 Interval 构造器缺少 end；只改为 FiniteSet(i) 后所有同范围项目测试通过；见 union_name_only、union_and_tag_constructor。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/generated.py)。

- 第 15 行：`s * type(s)(i) if hasattr(type(s), "__call__") else s`

## 其他错误

- sumsets 未定义，需先改为项目 Union 聚合才能暴露集合标签构造错误。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[union_name_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/union_name_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/batch_union_name_only.log)|
|[union_and_tag_constructor](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/union_and_tag_constructor.py)|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bb668ca95563/batch_union_and_tag_constructor.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
