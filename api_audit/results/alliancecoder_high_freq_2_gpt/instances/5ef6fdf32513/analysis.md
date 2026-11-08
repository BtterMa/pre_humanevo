# 第99条：5ef6fdf32513

项目 `django/django`；函数 `def _get_index_expressions(self, model, schema_editor)`。

历史基线 `19ce1d493ae7cbc1e704d338077b1f5f5e5769c9` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

返回 Python list 而非已解析的 ExpressionList，且遗漏 IndexExpression 包装。resolve_expression 接收的是有效 Query；没有上一轮 Manager.query 的 API 接收者错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|29|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5ef6fdf32513/runs/1792820157164086562_gold/test.log)|
|generated|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5ef6fdf32513/runs/1792820159511516077_generated/test.log)|

## 其他错误

- 返回 Python list 而非已解析的 ExpressionList，且遗漏 IndexExpression 包装。resolve_expression 接收的是有效 Query；没有上一轮 Manager.query 的 API 接收者错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
