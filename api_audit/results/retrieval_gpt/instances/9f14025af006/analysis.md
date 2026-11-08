# 第 139 条：9f14025af006

项目 `django/django`；函数 `def _ensure_not_in_transaction(self, schema_editor)`。

历史基线 `9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

事务保护判断可用，但 NotSupportedError 文案与项目要求不符；测试要求提示操作名称和 atomic=False。普通错误消息差异。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9f14025af006/runs/1792808759857388507_gold/test.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9f14025af006/runs/1792808763049630842_generated/test.log)|

## 其他错误

- 事务保护判断可用，但 NotSupportedError 文案与项目要求不符；测试要求提示操作名称和 atomic=False。普通错误消息差异。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
