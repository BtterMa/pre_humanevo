# 第 181 条：dbb1ded63bc7

项目 `pvlib/pvlib-python`；函数 `def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r)`。

历史基线 `ae848177c7cafae78e4a28a7f9871c29ac484f92`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

自行实现了项目已有的物理IAM和残差功能，但同时把输入数组当函数、把返回协议写成优化结果；多项非API错误遮挡，尚不能确认克隆的失败因果。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / suspected

自行实现了项目已有的物理IAM和残差功能，但同时把输入数组当函数、把返回协议写成优化结果；多项非API错误遮挡，尚不能确认克隆的失败因果。

API：`pvlib.iam.physical / _residual`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/generated.py)。

- 第 1 行：`def _martin_ruiz_to_physical(aoi, martin_ruiz_iam, weight, a_r):`
- 第 2 行：`"""Optimize parameters for a physical model using Martin-Ruiz's isotropic angular model."""`
- 第 13 行：`def physical_iam(aoi_deg, n, K, L):`
- 第 26 行：`def loss(x):`
- 第 28 行：`phys = physical_iam(aoi, n, K, L)`

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
