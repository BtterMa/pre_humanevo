# 第18条：9400f1b21cb5

项目 `astropy/astropy`；函数 `def _parse_format(cosmo: Any, format: _FormatType, /,) -> Cosmology`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

把私有 _CosmologyWrapper 直接传给 Cosmology.from_format；仅解包后相应 columns/len 错误消失。再修正布尔格式和错误消息即通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|303|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9400f1b21cb5/runs/1792819925899101415_gold/test.log)|
|generated|1|140|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9400f1b21cb5/runs/1792819928566472528_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

将内部包装对象当作可注册格式对象交给转换接口。

API：`Cosmology.from_format`。

unwrap_argument_only 消除包装器错误；unwrap_and_validation 原测试通过，303次调用。

[历史 API 定义与可用性](contract_evidence.json)。

- 第18行：`return Cosmology.from_format(cosmo, format=format)`

## 其他错误

- format 对 False_/True_、已有 Cosmology 的合法格式及异常类/文案处理错误。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[unwrap_argument_only](unwrap_argument_only.py)|1|160|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9400f1b21cb5/runs/1792820051087462415_unwrap_argument_only/test.log)|
|[unwrap_and_validation](unwrap_and_validation.py)|0|303|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9400f1b21cb5/runs/1792820054824296875_unwrap_and_validation/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
