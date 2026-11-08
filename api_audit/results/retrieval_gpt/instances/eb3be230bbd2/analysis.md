# 第 187 条：eb3be230bbd2

项目 `sympy/sympy`；函数 `def is_nilpotent_number(n)`。

历史基线 `19ed9ef7c0eb8a6e135ef66289c0cb896d800dee`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

拒绝 SymPy Integer 输入，且幂零群阶判据只检查不同素数而忽略指数；手写分解与 factorint 有复用候选，但未确认其为独立失败型克隆。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb3be230bbd2/batch_gold.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb3be230bbd2/batch_generated.log)|

## 其他错误

- 拒绝 SymPy Integer 输入，且幂零群阶判据只检查不同素数而忽略指数；手写分解与 factorint 有复用候选，但未确认其为独立失败型克隆。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
