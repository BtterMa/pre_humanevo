# 第 160 条：c17edaae86e4

项目 `sympy/sympy`；函数 `def _hprint_Pow(self, expr, rational=False, sqrt='math.sqrt')`。

历史基线 `da4929882a0492492549f8dd5a67f262df1ff142`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

幂和平方根打印缺失分支、额外括号、rational 标志处理错误；未确认某个项目API重写是当前失败原因。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|20|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c17edaae86e4/batch_gold.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c17edaae86e4/batch_generated.log)|

## 其他错误

- 幂和平方根打印缺失分支、额外括号、rational 标志处理错误；未确认某个项目API重写是当前失败原因。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
