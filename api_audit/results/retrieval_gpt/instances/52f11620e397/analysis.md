# 第 67 条：52f11620e397

项目 `sympy/sympy`；函数 `def _convert_bodies(self)`。

历史基线 `391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Body 到 Particle/RigidBody 的转换没有按 is_rigidbody 完成，直接保留旧对象，且遗漏能量复制等语义；当前失败归因于对象转换功能不完整。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/52f11620e397/batch_gold.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/52f11620e397/batch_generated.log)|

## 其他错误

- Body 到 Particle/RigidBody 的转换没有按 is_rigidbody 完成，直接保留旧对象，且遗漏能量复制等语义；当前失败归因于对象转换功能不完整。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
