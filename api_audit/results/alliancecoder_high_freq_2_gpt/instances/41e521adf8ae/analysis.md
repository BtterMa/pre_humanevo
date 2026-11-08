# 第153条：41e521adf8ae

项目 `sympy/sympy`；函数 `def _prime_decomp_maximal_ideal(I, p, ZK)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

PrimeIdeal(ZK,p,alpha,f) 要求正确的最大整环、二元生成表示与剩余次数，生成调用只有错误的三个实参。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|32|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41e521adf8ae/runs/1792820248108973837_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41e521adf8ae/runs/1792820252738882432_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

构造器缺 f 且参数角色/alpha 类型不符，同一调用根因计1。

API：`PrimeIdeal.__init__`。

prime_ideal_constructor 仅计算此构造调用所需 alpha/f 并修参数，原测试通过（32次目标调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第2行：`return PrimeIdeal(I, p, ZK)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[prime_ideal_constructor](prime_ideal_constructor.py)|0|32|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41e521adf8ae/runs/1792821816608855273_prime_ideal_constructor/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
