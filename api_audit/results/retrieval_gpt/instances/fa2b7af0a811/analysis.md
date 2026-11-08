# 第 198 条：fa2b7af0a811

项目 `sympy/sympy`；函数 `def dup_bernoulli(n, K)`。

历史基线 `8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Bernoulli 多项式系数按升幂存储后直接返回，项目要求降幂；仅反转返回系数后同范围项目测试通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_gold.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_generated.log)|

## 其他错误

- Bernoulli 多项式系数按升幂存储后直接返回，项目要求降幂；仅反转返回系数后同范围项目测试通过。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[descending_coefficients_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/descending_coefficients_only.py)|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_descending_coefficients_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
