# 第108条：6affdae3b3c1

项目 `pvlib/pvlib-python`；函数 `def complete_irradiance(solar_zenith,ghi=None,dhi=None,dni=None,dni_clear=None)`。

历史基线 `dd6062afdf86ac113ac53d7a493710f5c79b8935` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

cosd 名称未导入，项目实际经 tools.cosd 使用。irradiance_cosine_name_only 只修该名称、保留手写 DNI 计算即通过全部5次调用的测试，故 DNI API 仅为复用候选，不计克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/runs/1792820167697998538_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/runs/1792820172277308830_generated/test.log)|

## 其他错误

- cosd 名称未导入，项目实际经 tools.cosd 使用。irradiance_cosine_name_only 只修该名称、保留手写 DNI 计算即通过全部5次调用的测试，故 DNI API 仅为复用候选，不计克隆。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[irradiance_cosine_name_only](irradiance_cosine_name_only.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/runs/1792821190728761641_irradiance_cosine_name_only/test.log)|
|[irradiance_dni_api](irradiance_dni_api.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/runs/1792821194191679785_irradiance_dni_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
