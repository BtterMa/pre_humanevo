# 第 50 条：41e521adf8ae

项目 `sympy/sympy`；函数 `def _prime_decomp_maximal_ideal(I, p, ZK)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

调用 PrimeIdeal(ZK,p,I) 缺少必需 f，并将理想模块 I 当作 alpha 传入。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|32|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/batch_gold.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

调用 PrimeIdeal(ZK,p,I) 缺少必需 f，并将理想模块 I 当作 alpha 传入。

API：`PrimeIdeal.__init__(ZK,p,alpha,f,e=None)`。

仅构造正确 alpha 与 residue_degree 并修正该构造器调用后，相同项目测试通过；见 batch_prime_ideal_arguments_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/generated.py)。

- 第 27 行：`return PrimeIdeal(ZK, p, I)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[prime_ideal_arguments_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/prime_ideal_arguments_only.py)|0|32|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/41e521adf8ae/batch_prime_ideal_arguments_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
