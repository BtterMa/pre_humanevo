# 第 134 条：98010bd9270f

项目 `django/django`；函数 `def _column_generated_sql(self, field)`。

历史基线 `cafe7266ee69f7e017ddbc0d440084ace559b04b`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

只返回 %s 占位符，未生成 GENERATED ALWAYS 语句；没有项目内API调用或实际功能重写，属于功能未实现。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|25|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98010bd9270f/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98010bd9270f/batch_generated.log)|

## 其他错误

- 只返回 %s 占位符，未生成 GENERATED ALWAYS 语句；没有项目内API调用或实际功能重写，属于功能未实现。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
