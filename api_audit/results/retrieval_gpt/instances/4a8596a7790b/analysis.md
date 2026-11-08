# 第 62 条：4a8596a7790b

项目 `sympy/sympy`；函数 `def is_sq_maxrank_HNF(dm)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

把上三角HNF误判为仅允许对角矩阵，并遗漏整数域、正对角与余项范围等条件，属于HNF判定算法错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4a8596a7790b/batch_gold.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4a8596a7790b/batch_generated.log)|

## 其他错误

- 把上三角HNF误判为仅允许对角矩阵，并遗漏整数域、正对角与余项范围等条件，属于HNF判定算法错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
