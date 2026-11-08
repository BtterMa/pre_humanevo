# 第27条：59e19706d51d

项目 `django/django`；函数 `def deconstruct(self)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把 Index.deconstruct 的逻辑放到迁移 RenameIndex 类，self.name/fields 等属性不存在。整体功能/接收对象假设错误，未调用项目方法前即失败。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/59e19706d51d/runs/1792819962045943162_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/59e19706d51d/runs/1792819963549339748_generated/test.log)|

## 其他错误

- 把 Index.deconstruct 的逻辑放到迁移 RenameIndex 类，self.name/fields 等属性不存在。整体功能/接收对象假设错误，未调用项目方法前即失败。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
