# 第151条：68519a9eca55

项目 `sympy/sympy`；函数 `def submodule_from_gens(self, gens, hnf=True, hnf_modulus=None)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

把带分母的生成元直接传给整格 represent，违反该转换接口的可表示性前提。统一分母后再构造相应 Submodule，可保留原数学表示。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|196|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/68519a9eca55/runs/1792820239840808060_gold/test.log)|
|generated|1|64|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/68519a9eca55/runs/1792820244743916449_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

向整数基表示接口传入尚未清除分母的 ModuleElement。

API：`PowerBasis.represent / Submodule`。

integral_representations_only 消除 ClosureFailure；integral_and_denominator 修正共同表示后只剩空生成元校验；submodule_empty_guard 全77项测试通过（196次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第30行：`cols = [self.represent(g) for g in gens]`
- 第36行：`return Submodule(self, W)`

## 其他错误

- 缺少空生成元 ValueError；共同分母同时要传给 Submodule，是同一表示根因，未重复计数。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[integral_representations_only](integral_representations_only.py)|1|73|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/68519a9eca55/runs/1792821813983680682_integral_representations_only/test.log)|
|[integral_and_denominator](integral_and_denominator.py)|1|195|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/68519a9eca55/runs/1792821816643127084_integral_and_denominator/test.log)|
|[submodule_empty_guard](submodule_empty_guard.py)|0|196|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/68519a9eca55/runs/1792821820834759984_submodule_empty_guard/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
