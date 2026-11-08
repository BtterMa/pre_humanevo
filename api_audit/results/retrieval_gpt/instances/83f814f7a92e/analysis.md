# 第 118 条：83f814f7a92e

项目 `sympy/sympy`；函数 `def cse_release_variables(r, e)`。

历史基线 `eec3dd610b00970d522a90517d1251f87539167c`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

误解 CSE 输入 r 为符号列表而非(符号,表达式)对，并返回错误结构；项目调用方解包失败，属于输入/返回协议实现错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_generated.log)|

## 其他错误

- 误解 CSE 输入 r 为符号列表而非(符号,表达式)对，并返回错误结构；项目调用方解包失败，属于输入/返回协议实现错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
