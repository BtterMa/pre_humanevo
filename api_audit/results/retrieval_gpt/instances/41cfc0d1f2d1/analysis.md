# 第 49 条：41cfc0d1f2d1

项目 `django/django`；函数 `def _validate_force_insert(cls, force_insert)`。

历史基线 `601ffb0da3a8c3900164b356c585650c00d238b0`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

force_insert 的 issubclass 方向反了，且模型类型校验/布尔语义不符。Python 类型判断和逻辑错误，不是已观察到的项目 API 调用契约错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|36|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41cfc0d1f2d1/batch_gold.log)|
|generated|1|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41cfc0d1f2d1/batch_generated.log)|

## 其他错误

- force_insert 的 issubclass 方向反了，且模型类型校验/布尔语义不符。Python 类型判断和逻辑错误，不是已观察到的项目 API 调用契约错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
