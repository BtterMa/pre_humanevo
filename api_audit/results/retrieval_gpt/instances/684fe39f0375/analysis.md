# 第 87 条：684fe39f0375

项目 `sympy/sympy`；函数 `def _parse_Function(*args)`。

历史基线 `69662b4fb4a9c585742da50ff33c5ba896108f23`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

把 Mathematica Slot 当成普通自由符号解析，产生零参数 Lambda；属于占位符绑定算法错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_generated.log)|

## 其他错误

- 把 Mathematica Slot 当成普通自由符号解析，产生零参数 Lambda；属于占位符绑定算法错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
