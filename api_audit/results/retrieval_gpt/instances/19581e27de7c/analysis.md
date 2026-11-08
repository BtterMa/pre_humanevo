# 第 18 条：19581e27de7c

项目 `astropy/astropy`；函数 `def __array_function__(self, function, types, args, kwargs)`。

历史基线 `c1942395eef233d9c60e19fc523fa24c320bd672`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

绕过 Distribution 的函数 helper 与结果封装协议，手工直接执行 NumPy 函数导致结构化 dtype/分布语义错误。保留前面分支，只替换末尾适配片段后原测试通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/batch_gold.log)|
|generated|1|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工函数透传替代项目分布适配及封装流程。

API：`FUNCTION_HELPERS; Distribution._result_as_distribution`。

function_adapters_only：退出码 0，目标调用24次；原生成失败。修复只替换末尾 wrapped/直接执行分支。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/generated.py)。

- 第 97 行：`wrapped = getattr(function, "__wrapped__", None)`
- 第 102 行：`return function(*args, **kwargs)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[function_adapters_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/function_adapters_only.py)|0|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/19581e27de7c/runs/1792808570825681017_function_adapters_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
