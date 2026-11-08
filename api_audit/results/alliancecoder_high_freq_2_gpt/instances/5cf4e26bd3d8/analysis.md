# 第184条：5cf4e26bd3d8

项目 `sympy/sympy`；函数 `def ecm(n, B1=10000, B2=100000, max_curve=200, seed=1234)`。

历史基线 `61469dab5e6d864c4f5ad4735067ab86428e66ca` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

历史 ecm_one_factor 不接受 seed 关键字；种子需要设置到模块随机源。只修 helper 调用后原 slow 测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/runs/1792820387156331329_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/runs/1792820401990577431_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

传入不存在的 seed 关键字。

API：`ecm_one_factor`。

ecm_factor_arguments 保留手工试除/栈处理，正确设置种子并去掉该关键字，原 test_ecm 通过（10次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第41行：`f = ecm_one_factor(m, B1=B1, B2=B2, max_curve=max_curve, seed=seed)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[ecm_factor_arguments](ecm_factor_arguments.py)|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/runs/1792821852186114653_ecm_factor_arguments/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
