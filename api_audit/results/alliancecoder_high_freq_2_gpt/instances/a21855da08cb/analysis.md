# 第64条：a21855da08cb

项目 `django/django`；函数 `def constraint_sql(self, model, schema_editor)`。

历史基线 `cf79f92abee2ff5fd4fdcc1a124129a9773805b8` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把 ExclusionConstraint 当作有 fields 的唯一约束，首先不存在 fields；整体生成了另一类约束的逻辑。当前测试未执行到 _create_unique_sql，不能仅凭静态错误调用判断数量。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a21855da08cb/runs/1792820069778392970_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a21855da08cb/runs/1792820072486892295_generated/test.log)|

## 其他错误

- 把 ExclusionConstraint 当作有 fields 的唯一约束，首先不存在 fields；整体生成了另一类约束的逻辑。当前测试未执行到 _create_unique_sql，不能仅凭静态错误调用判断数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
