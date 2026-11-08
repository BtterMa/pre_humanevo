# 第 16 条：16badfc6202c

项目 `sympy/sympy`；函数 `def nullspace_from_rref(A, pivots=None)`。

历史基线 `feb31ed7e161c5389bc614f51040c77c6301fcdf`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

零空间基底的行列方向和非单位枢轴处理错误。A.new 的调用形态合法，但传入的数据来自错误算法；没有将数学结果不正确机械算成构造 API 误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|22|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16badfc6202c/batch_gold.log)|
|generated|1|21|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/16badfc6202c/batch_generated.log)|

## 其他错误

- 零空间基底的行列方向和非单位枢轴处理错误。A.new 的调用形态合法，但传入的数据来自错误算法；没有将数学结果不正确机械算成构造 API 误用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
