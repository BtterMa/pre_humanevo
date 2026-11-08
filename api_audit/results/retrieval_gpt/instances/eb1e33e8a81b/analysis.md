# 第 186 条：eb1e33e8a81b

项目 `django/django`；函数 `def database_backwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

逆向操作直接反转状态参数调用前向API，却未反转索引名称及其执行上下文，查找错误索引。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

逆向操作直接反转状态参数调用前向API，却未反转索引名称及其执行上下文，查找错误索引。

API：`RenameIndex.database_forwards`。

只修正该委托调用的操作名称、状态顺序及恢复步骤，同样7项项目测试通过；见 reverse_operation_context_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/generated.py)。

- 第 19 行：`if hasattr(self, "database_forwards"):`
- 第 20 行：`return self.database_forwards(app_label, schema_editor, to_state, from_state)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[reverse_operation_context_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/reverse_operation_context_only.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eb1e33e8a81b/batch_reverse_operation_context_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
