# 第152条：4a8596a7790b

项目 `sympy/sympy`；函数 `def is_sq_maxrank_HNF(dm)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

DomainMatrix[i,j] 返回 DomainScalar，并非 Domain 原生元素；生成代码直接传给域判符号/取模逻辑。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a8596a7790b/runs/1792820247285586547_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a8596a7790b/runs/1792820251933302974_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

误解矩阵索引 API 的返回类型。

API：`DomainMatrix.__getitem__ / DomainScalar.element`。

domain_scalar_elements 消除 DomainScalar 比较 TypeError；hnf_remainder_condition 再修数学判据后通过，整数域守卫变体也通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第17行：`d = dm[i, i]`
- 第25行：`if dm[i, j] != zero:`
- 第30行：`a = dm[i, j]`

## 其他错误

- HNF 要求 0<=a<d，而不是 a 能被 d 整除；缺少整数域前提。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[domain_scalar_elements](domain_scalar_elements.py)|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a8596a7790b/runs/1792821815508822197_domain_scalar_elements/test.log)|
|[hnf_remainder_condition](hnf_remainder_condition.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a8596a7790b/runs/1792821819587363653_hnf_remainder_condition/test.log)|
|[hnf_integer_domain](hnf_integer_domain.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a8596a7790b/runs/1792821821606778377_hnf_integer_domain/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
