# 第158条：3068430da9e4

项目 `sympy/sympy`；函数 `def field_isomorphism_factor(a, b)`。

历史基线 `4028a7f59d16afa9d9e2f55c465d040ceeec06bf` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

AlgebraicNumber 没有 ext。排除该名称后仍没有在扩域中分解，某些嵌入测试继续失败；尚不能区分完整接口误用数量与算法问题。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|41|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/runs/1792820263005904652_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/runs/1792820276565767755_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / suspected

代数数表示与分解域的接口假设待进一步验证。

API：`AlgebraicNumber / factor_list`。

algebraic_number_ext_name 消除 AttributeError 并修复一个测试，仍有域嵌入断言失败。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`ext = b.ext`
- 第8行：`factors = minpoly.rep.factor_list()[1]`

## 其他错误

- 分解缺少 extension=b；返回像和实嵌入符号选择不完整。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[algebraic_number_ext_name](algebraic_number_ext_name.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/runs/1792821991979069783_algebraic_number_ext_name/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
