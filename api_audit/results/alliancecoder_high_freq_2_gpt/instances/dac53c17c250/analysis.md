# 第154条：dac53c17c250

项目 `sympy/sympy`；函数 `ef prime_decomp(p, T=None, ZK=None, dK=None, radical=None)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

round_two 返回 (ZK,dK) 元组，生成代码把它当有 ZK 属性的对象。只修返回处理后首批异常消失，仍有不存在的分解 helper。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|42|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dac53c17c250/runs/1792820248730185194_gold/test.log)|
|generated|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dac53c17c250/runs/1792820253256156288_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

错误读取项目 API 的返回协议。

API：`round_two`。

round_two_return_protocol 解包元组后消除 tuple.ZK；剩 prime_decomp_maximal_ideal/nonmaximal_ideal 的 NameError，未完成整函数归因。

[历史 API 定义与可用性](contract_evidence.json)。

- 第6行：`ZK = round_two(T, radicals={p: radical}).ZK`

## 其他错误

- 分解算法与 helper 版本名称、形式条件校验不完整。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[round_two_return_protocol](round_two_return_protocol.py)|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dac53c17c250/runs/1792821820652514162_round_two_return_protocol/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
