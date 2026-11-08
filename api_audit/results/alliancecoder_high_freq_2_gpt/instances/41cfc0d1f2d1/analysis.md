# 第50条：41cfc0d1f2d1

项目 `django/django`；函数 `def _validate_force_insert(cls, force_insert)`。

历史基线 `601ffb0da3a8c3900164b356c585650c00d238b0` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

issubclass(member,cls) 方向反了，且 isinstance(type) 不等同于模型元类；Python 类型逻辑错误，不计项目内 API。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|36|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/runs/1792820033526421126_gold/test.log)|
|generated|1|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/runs/1792820034417407583_generated/test.log)|

## 其他错误

- issubclass(member,cls) 方向反了，且 isinstance(type) 不等同于模型元类；Python 类型逻辑错误，不计项目内 API。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
