# 第 123 条：8bcbb4c131df

项目 `sympy/sympy`；函数 `def _print_FunctionMatrix(self, expr)`。

历史基线 `a2beda4187ec0d1cbfda74a7bc1d090e86375d87`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

返回符号 FunctionMatrix 表达式而非可执行 NumPy fromfunction 代码；属于目标语言代码生成错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8bcbb4c131df/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8bcbb4c131df/batch_generated.log)|

## 其他错误

- 返回符号 FunctionMatrix 表达式而非可执行 NumPy fromfunction 代码；属于目标语言代码生成错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
