# 第 22 条：210e3b160c35

项目 `sympy/sympy`；函数 `def _get_matrix(self, expr, sparse=False)`。

历史基线 `2d700c4b3c0871a26741456787b0555eed9d5546`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

生成函数返回描述性矩阵字符串，没有输出 Maple Matrix([...], storage=...) 表达式。属于输出功能未实现，未确认项目API契约违规。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|19|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/210e3b160c35/batch_gold.log)|
|generated|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/210e3b160c35/batch_generated.log)|

## 其他错误

- 生成函数返回描述性矩阵字符串，没有输出 Maple Matrix([...], storage=...) 表达式。属于输出功能未实现，未确认项目API契约违规。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
