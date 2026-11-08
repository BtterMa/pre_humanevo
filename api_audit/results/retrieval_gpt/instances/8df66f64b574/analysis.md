# 第 127 条：8df66f64b574

项目 `sympy/sympy`；函数 `def _set_linear_velocity(self)`。

历史基线 `5794faca9bb071c6075cd43bb91fcabcfc67a677`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

未建立 child_point 到 parent_point 的位置关系，后续 pos_from 找不到连接路径。属于运动学初始化遗漏。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_generated.log)|

## 其他错误

- 未建立 child_point 到 parent_point 的位置关系，后续 pos_from 找不到连接路径。属于运动学初始化遗漏。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
