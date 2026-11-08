# 第157条：01d54579da44

项目 `sympy/sympy`；函数 `def field_isomorphism_pslq(a, b)`。

历史基线 `4028a7f59d16afa9d9e2f55c465d040ceeec06bf` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

多处导入路径不存在；排除它们后，AlgebraicNumber 上又调用没有的 degree，实际次数接口位于 minpoly。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|68|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/01d54579da44/runs/1792820257620442158_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/01d54579da44/runs/1792820269346008706_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把 Poly 的 degree 方法用到 AlgebraicNumber 接收者。

API：`AlgebraicNumber.minpoly / Poly.degree`。

isomorphism_imports_removed 暴露 degree AttributeError；isomorphism_degree_receiver 修正后进入错误算法的断言失败。

[历史 API 定义与可用性](contract_evidence.json)。

- 第10行：`n = a.degree()`

## 其他错误

- 旧版本不存在 utilities/subfield 等导入路径；PSLQ 被误写成 isolate，异常被吞掉；未穷尽后续 API 问题。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[isomorphism_imports_removed](isomorphism_imports_removed.py)|1|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/01d54579da44/runs/1792821821062955396_isomorphism_imports_removed/test.log)|
|[isomorphism_degree_receiver](isomorphism_degree_receiver.py)|1|43|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/01d54579da44/runs/1792821830625875392_isomorphism_degree_receiver/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
