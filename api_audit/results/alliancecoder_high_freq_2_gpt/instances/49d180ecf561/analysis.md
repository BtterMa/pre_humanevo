# 第63条：49d180ecf561

项目 `django/django`；函数 `def _get_condition_sql(self, compiler, schema_editor, query)`。

历史基线 `cf79f92abee2ff5fd4fdcc1a124129a9773805b8` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

忽略 self.condition，直接读取尚未构建条件的 query.where，生成无 WHERE 的排斥约束而误拒绝合法数据。属于条件构造功能遗漏，不因缺少 build_where 一次调用就认定克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/49d180ecf561/runs/1792820067971509985_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/49d180ecf561/runs/1792820071321154633_generated/test.log)|

## 其他错误

- 忽略 self.condition，直接读取尚未构建条件的 query.where，生成无 WHERE 的排斥约束而误拒绝合法数据。属于条件构造功能遗漏，不因缺少 build_where 一次调用就认定克隆。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
