# 第114条：dbb1ded63bc7

项目 `pvlib/pvlib-python`；函数 `def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r)`。

历史基线 `ae848177c7cafae78e4a28a7f9871c29ac484f92` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

手工物理模型/残差和输入权重处理疑似可复用 physical/_residual，但首先把 weight 函数强转浮点；返回协议也整体不符。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/runs/1792820174522740427_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/runs/1792820176134765355_generated/test.log)|

## 问题与因果证据

### 1. api_clone / suspected

手工物理模型是否构成失败型 API 克隆尚未单独隔离。

API：`physical / _residual`。

原测试首先 TypeError float(function)，优化、模型参数顺序、返回三元组仍有多处功能错误，未计 confirmed。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`def residual(n, K, L):`
- 第17行：`physical_iam = np.maximum(tau / tau0, 0)`
- 第18行：`diff = physical_iam - martin_ruiz_iam`

## 其他错误

- 权重本应为 callable；目标应返回残差函数、猜测和边界，而非已优化的 n 与 callable。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
