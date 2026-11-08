# 第14条：8527a891e224

项目 `astropy/astropy`；函数 `def _filter_non_finite(self, x, y, z=None)`。

历史基线 `fe3486171d866c758d27470f0100c92f1d4c2f84` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

一维分支只返回 x,y，调用方要求 x,y,None；同时遗漏 AstropyUserWarning 和因变量过滤要求。普通返回协议/功能遗漏。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8527a891e224/runs/1792819914116502456_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8527a891e224/runs/1792819916005279117_generated/test.log)|

## 其他错误

- 一维分支只返回 x,y，调用方要求 x,y,None；同时遗漏 AstropyUserWarning 和因变量过滤要求。普通返回协议/功能遗漏。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
