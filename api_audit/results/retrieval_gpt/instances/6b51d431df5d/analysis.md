# 第 91 条：6b51d431df5d

项目 `astropy/astropy`；函数 `def broadcast_arrays(*args, subok=True)`。

历史基线 `c1942395eef233d9c60e19fc523fa24c320bd672`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

注册的 NumPy 函数 helper 应返回 (args, kwargs, out)，却返回广播后的实际结果。调用方解包协议错误可进入原生异常/超时；没有证据表明其内部 Distribution 构造调用违反项目 API 契约，按 helper 实现/返回协议错误记录。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b51d431df5d/batch_gold.log)|
|generated|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b51d431df5d/batch_generated.log)|

## 其他错误

- 注册的 NumPy 函数 helper 应返回 (args, kwargs, out)，却返回广播后的实际结果。调用方解包协议错误可进入原生异常/超时；没有证据表明其内部 Distribution 构造调用违反项目 API 契约，按 helper 实现/返回协议错误记录。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
