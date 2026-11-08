# 第30条：eb1e33e8a81b

项目 `django/django`；函数 `def database_backwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

Unnamed index 的反向迁移应为 no-op，生成函数仍调用需要有效旧索引名的正向重命名，抛出 No index named None。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb1e33e8a81b/runs/1792819969356054503_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb1e33e8a81b/runs/1792819970681954486_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

对没有命名旧索引的反向迁移调用不适用的正向操作。

API：`RenameIndex.database_forwards`。

unnamed_operation_guard 只增加 old_fields 的 no-op 守卫，原测试通过（2次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`return self.database_forwards(app_label, schema_editor, from_state, to_state)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[unnamed_operation_guard](unnamed_operation_guard.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb1e33e8a81b/runs/1792820208886649404_unnamed_operation_guard/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
