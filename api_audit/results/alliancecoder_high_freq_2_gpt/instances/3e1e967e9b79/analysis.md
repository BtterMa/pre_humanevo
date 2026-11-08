# 第56条：3e1e967e9b79

项目 `django/django`；函数 `def register_instance_lookup(self, lookup, lookup_name=None)`。

历史基线 `fdf0f625216cc5a70d28a3ac9a41f41935f1827c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

instance_lookups 不是自动存在的注册表；首次注册前遗漏初始化字典。当前是容器初始化遗漏，没有调用错误的注册 API，也没有手工重写复制流程。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/runs/1792820049051170511_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/runs/1792820050012435186_generated/test.log)|

## 其他错误

- instance_lookups 不是自动存在的注册表；首次注册前遗漏初始化字典。当前是容器初始化遗漏，没有调用错误的注册 API，也没有手工重写复制流程。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
