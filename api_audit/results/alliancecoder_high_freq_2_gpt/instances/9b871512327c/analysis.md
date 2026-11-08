# 第200条：9b871512327c

项目 `sympy/sympy`；函数 `def _eval_evalf(self, prec)`。

历史基线 `65e7294640461f305921fa36a57b5bdc1ff85eeb` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

_eval_evalf 收到二进制位精度，而 Expr.evalf 接收十进制位数。只转换精度单位后原测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/runs/1792820435881559560_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/runs/1792820438009616982_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把二进制位数当十进制精度传给系数 evalf。

API：`Expr.evalf / prec_to_dps`。

evalf_precision_conversion 仅改 coeff.evalf 的精度，2项测试通过（4次目标调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`d += coeff.evalf(prec) * (first | second)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[evalf_precision_conversion](evalf_precision_conversion.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/runs/1792821908345998750_evalf_precision_conversion/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
