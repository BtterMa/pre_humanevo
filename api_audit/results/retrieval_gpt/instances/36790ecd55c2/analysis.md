# 第 38 条：36790ecd55c2

项目 `sympy/sympy`；函数 `def apply_load(self, order, load)`。

历史基线 `68a011f75ec8a2c2edb2f3ee7de2349af0b0d567`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

载荷写入自行添加的 _point_loads/_distributed_load，没有维护 cable 对外 loads 的实际状态与坐标结构。测试比较 loads 得到空字典；记为状态更新/功能实现错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36790ecd55c2/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36790ecd55c2/batch_generated.log)|

## 其他错误

- 载荷写入自行添加的 _point_loads/_distributed_load，没有维护 cable 对外 loads 的实际状态与坐标结构。测试比较 loads 得到空字典；记为状态更新/功能实现错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
