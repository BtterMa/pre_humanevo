# 第149条：734d0759cdb4

项目 `sympy/sympy`；函数 `def _apply_Dedekind_criterion(T, p)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

把 Poly 当作具有 mod/symbol/dom 的其他代数对象。局部修正前两个名称后仍失败于 dom；算法还返回错误类型。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|82|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/734d0759cdb4/runs/1792820239036131944_gold/test.log)|
|generated|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/734d0759cdb4/runs/1792820243688564271_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / suspected

公开多项式属性接口/接收者对象假设错误的具体计数仍待隔离。

API：`Poly`。

dedekind_polynomial_attributes 从 Poly.mod 转为 Poly.dom AttributeError，未得到独立完整调用契约修复。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`f = T.mod`
- 第6行：`x = T.symbol`
- 第10行：`fp = f.set_domain(T.dom.convert(p).parent() if hasattr(T.dom.convert(p), "parent") else T.dom).trunc(p)`

## 其他错误

- Dedekind 判据与返回值应为 (U_bar,m)，不是 (bool,n)。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[dedekind_polynomial_attributes](dedekind_polynomial_attributes.py)|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/734d0759cdb4/runs/1792821989853975091_dedekind_polynomial_attributes/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
