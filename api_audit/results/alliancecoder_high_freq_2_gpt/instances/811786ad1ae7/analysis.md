# 第44条：811786ad1ae7

项目 `django/django`；函数 `def __new__(metacls, classname, bases, classdict)`。

历史基线 `25706d728536fea88e12f62856de7c4b569ae282` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

未从 Enum 元组值中剥离翻译标签，交给标准库 EnumMeta 后无法构造整数成员；还遗漏重复值检查。普通枚举预处理错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|33|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/runs/1792820018961915584_gold/test.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/runs/1792820021133721692_generated/test.log)|

## 其他错误

- 未从 Enum 元组值中剥离翻译标签，交给标准库 EnumMeta 后无法构造整数成员；还遗漏重复值检查。普通枚举预处理错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
