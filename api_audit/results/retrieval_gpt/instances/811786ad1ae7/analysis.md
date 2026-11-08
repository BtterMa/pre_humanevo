# 第 115 条：811786ad1ae7

项目 `django/django`；函数 `def __new__(metacls, classname, bases, classdict)`。

历史基线 `25706d728536fea88e12f62856de7c4b569ae282`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

未先拆分 Django Choices 标签再构造 Enum，直接交给标准库 EnumMeta 导致标签被当作数值。当前调用失败发生在标准库接口，按项目内API统计范围不计误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|33|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/811786ad1ae7/batch_gold.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/811786ad1ae7/batch_generated.log)|

## 其他错误

- 未先拆分 Django Choices 标签再构造 Enum，直接交给标准库 EnumMeta 导致标签被当作数值。当前调用失败发生在标准库接口，按项目内API统计范围不计误用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
