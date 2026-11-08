# 第 19 条：1d0ebea552eb

项目 `sympy/sympy`；函数 `def _print_Pow(self, expr, **kwargs)`。

历史基线 `2d700c4b3c0871a26741456787b0555eed9d5546`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Maple 幂运算需要 ^，生成实现使用 Python **，并遗漏负浮点半次幂处理。已观察失败属于输出语法/算法分支错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|50|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1d0ebea552eb/batch_gold.log)|
|generated|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1d0ebea552eb/batch_generated.log)|

## 其他错误

- Maple 幂运算需要 ^，生成实现使用 Python **，并遗漏负浮点半次幂处理。已观察失败属于输出语法/算法分支错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
