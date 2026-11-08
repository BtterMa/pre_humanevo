# 第 133 条：968076be2e38

项目 `sympy/sympy`；函数 `def companion(kls, poly)`。

历史基线 `94fb720696f5f5d12bad8bc813699fd696afd2fb`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

通过 kls.zeros 构造不可变矩阵后逐项赋值，违反不可变矩阵接口。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/batch_gold.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

通过 kls.zeros 构造不可变矩阵后逐项赋值，违反不可变矩阵接口。

API：`ImmutableDenseMatrix.__setitem__`。

只调整构造阶段使用可变矩阵、完成后转回 kls，相同项目测试通过；见 mutable_construction_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/generated.py)。

- 第 31 行：`M = kls.zeros(n)`
- 第 34 行：`M[i, i - 1] = 1`
- 第 37 行：`M[i, n - 1] = -coeffs[n - i]`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[mutable_construction_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/mutable_construction_only.py)|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/968076be2e38/batch_mutable_construction_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
