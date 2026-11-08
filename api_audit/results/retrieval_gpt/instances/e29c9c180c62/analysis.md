# 第 183 条：e29c9c180c62

项目 `django/django`；函数 `def rename_index(self, app_label, model_name, old_index_name, new_index_name)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

ProjectState.rename_index 本应修改迁移状态，生成实现误做数据库 DDL，首先要求不存在的 schema_editor 而抛 AttributeError。功能层次错误/状态修改遗漏；未实际执行的 execute/cursor 分支不计 API 误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/e29c9c180c62/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/e29c9c180c62/batch_generated.log)|

## 其他错误

- ProjectState.rename_index 本应修改迁移状态，生成实现误做数据库 DDL，首先要求不存在的 schema_editor 而抛 AttributeError。功能层次错误/状态修改遗漏；未实际执行的 execute/cursor 分支不计 API 误用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
