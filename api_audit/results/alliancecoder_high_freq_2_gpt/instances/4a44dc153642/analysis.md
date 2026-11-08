# 第10条：4a44dc153642

项目 `astropy/astropy`；函数 `def _result_as_distribution(self, result, out, ncore_out=None, axis=None)`。

历史基线 `c1942395eef233d9c60e19fc523fa24c320bd672` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

不区分标量/已有 Distribution 而强制构造 Distribution，首先使 geocentric 测试因形状失败。加构造前置条件后该错误消失，但 geodetic gufunc 还有返回协议错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|54|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792819906986027357_gold/test.log)|
|generated|1|39|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792819909187740073_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

向要求样本轴的 Distribution 构造器传标量/不需封装的结果。

API：`Distribution.__new__`。

distribution_constructor_guard 消除 geocentric 的 reshape 错误；constructor_axis_and_list 后 geodetic 仍失败，完整归因未结束。

[历史 API 定义与可用性](contract_evidence.json)。

- 第26行：`return Distribution(result)`
- 第38行：`return Distribution(result)`

## 其他错误

- gufunc 轴、out/list 协议与额外类型检查尚有未隔离的错误。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[distribution_constructor_guard](distribution_constructor_guard.py)|1|58|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792820048022719254_distribution_constructor_guard/test.log)|
|[constructor_and_axis](constructor_and_axis.py)|1|58|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792820208885721018_constructor_and_axis/test.log)|
|[constructor_axis_and_list](constructor_axis_and_list.py)|1|64|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792820381464267692_constructor_axis_and_list/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
