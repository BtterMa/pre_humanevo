# 第 96 条：70260742c295

项目 `sympy/sympy`；函数 `def schur_partition(n)`。

历史基线 `cd86e3c3335a7f43379185c239619c576522ef4a`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Schur 分拆使用贪心放置，且 n<1 返回空列表，不满足历史测试要求的递归构造及异常。辅助函数存在并不足以证明克隆；当前记录普通算法与边界错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/70260742c295/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/70260742c295/batch_generated.log)|

## 其他错误

- Schur 分拆使用贪心放置，且 n<1 返回空列表，不满足历史测试要求的递归构造及异常。辅助函数存在并不足以证明克隆；当前记录普通算法与边界错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
