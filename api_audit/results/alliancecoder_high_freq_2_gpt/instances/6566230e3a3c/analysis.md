# 第112条：6566230e3a3c

项目 `pvlib/pvlib-python`；函数 `def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None)`。

历史基线 `46851d91bb70e9b5521feb7ec119b057ec3d7f70` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

只遗漏太阳天顶角>=90时的气团质量上限。airmass_boundary_only 保留手写公式，仅补边界处理就通过8次调用所在测试，不计 get_relative_airmass 克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/runs/1792820172526981527_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/runs/1792820171663246587_generated/test.log)|

## 其他错误

- 只遗漏太阳天顶角>=90时的气团质量上限。airmass_boundary_only 保留手写公式，仅补边界处理就通过8次调用所在测试，不计 get_relative_airmass 克隆。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[airmass_boundary_only](airmass_boundary_only.py)|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/runs/1792821196744463818_airmass_boundary_only/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
