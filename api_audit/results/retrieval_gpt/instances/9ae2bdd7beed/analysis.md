# 第 136 条：9ae2bdd7beed

项目 `sympy/sympy`；函数 `def do_convert(self, expr, indices)`。

历史基线 `3e8695add7a25c8d70aeba7d6137496df02863fd`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

导入历史版本不存在的 ArrayPermutation，改为现有类后继续暴露转换逻辑未实现；导入错误是否归入调用型API误用需复核。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|20|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / suspected

导入历史版本不存在的 ArrayPermutation，改为现有类后继续暴露转换逻辑未实现；导入错误是否归入调用型API误用需复核。

API：`ArrayPermutation / PermuteDims`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/generated.py)。

- 第 5 行：`ArrayPermutation, ArrayTensorProduct, PermuteDims,`
- 第 29 行：`if isinstance(e, ArrayPermutation):`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[existing_permutation_class_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/existing_permutation_class_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9ae2bdd7beed/batch_existing_permutation_class_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
