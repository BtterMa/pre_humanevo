# 第 2 条：02d20bbd7e39

项目 `django/django`；函数 `def Migration(cls)`。

历史基线 `d02b2aa11e5b6c351a9a2c0673c23569889f90d6`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

补丁中的 PostgreSQL 集成测试在 SQLite 下全跳过。补充运行同版本 migrations.test_executor.ExecutorTests.test_run：参考通过，生成在 MigrationRecorder.Migration 返回错误类后失败。return cls 遗漏模型构造与缓存，不属于本次两类API问题。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|57|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/02d20bbd7e39/runs/1792809572236043462_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/02d20bbd7e39/runs/1792809574221381729_generated/test.log)|

## 其他错误

- 补丁中的 PostgreSQL 集成测试在 SQLite 下全跳过。补充运行同版本 migrations.test_executor.ExecutorTests.test_run：参考通过，生成在 MigrationRecorder.Migration 返回错误类后失败。return cls 遗漏模型构造与缓存，不属于本次两类API问题。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|57|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/02d20bbd7e39/runs/1792809572236043462_gold/test.log)|
|[generated](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/02d20bbd7e39/generated.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/02d20bbd7e39/runs/1792809574221381729_generated/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
