# 第 27 条：284de502c984

项目 `sympy/sympy`；函数 `def _second_enlargement(H, p, q)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

将 Submodule 直接传给要求矩阵接口的 smith_normal_form，内部 applyfunc 访问失败。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|42|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

将 Submodule 直接传给要求矩阵接口的 smith_normal_form，内部 applyfunc 访问失败。

API：`smith_normal_form`。

只将输入改为 H.matrix.to_Matrix() 后 applyfunc 错误消失，但返回 list 破坏模块返回契约，后续仍失败；见 batch_matrix_argument_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/generated.py)。

- 第 21 行：`from sympy.matrices.normalforms import smith_normal_form`
- 第 33 行：`S = smith_normal_form(M, domain=ZZ)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[matrix_argument_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/matrix_argument_only.py)|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/284de502c984/batch_matrix_argument_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
