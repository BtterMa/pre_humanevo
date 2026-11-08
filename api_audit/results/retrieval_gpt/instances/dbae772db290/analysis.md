# 第 180 条：dbae772db290

项目 `pytest-dev/pytest`；函数 `def pytest_sessionfinish(session, exitstatus: Union[int, ExitCode])`。

历史基线 `646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

根据不存在的 basetemp_policy/basetemp 字段判断清理，未使用该历史版本的内部保留策略状态；主要为内部数据布局/功能实现错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_gold.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_generated.log)|

## 其他错误

- 根据不存在的 basetemp_policy/basetemp 字段判断清理，未使用该历史版本的内部保留策略状态；主要为内部数据布局/功能实现错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
