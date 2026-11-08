# 第110条：65a699905c02

项目 `pvlib/pvlib-python`；函数 `def schlick_diffuse(surface_tilt)`。

历史基线 `eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

用经验有效角度模型替代要求的天空/地面解析积分，数值断言不符。没有项目 API 接口调用错误证据，属于数学模型错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/runs/1792820168861168172_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/runs/1792820170572300695_generated/test.log)|

## 其他错误

- 用经验有效角度模型替代要求的天空/地面解析积分，数值断言不符。没有项目 API 接口调用错误证据，属于数学模型错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
