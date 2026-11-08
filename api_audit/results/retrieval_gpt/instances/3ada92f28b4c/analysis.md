# 第 43 条：3ada92f28b4c

项目 `django/django`；函数 `def _get_expression_sql(self, compiler, connection, query)`。

历史基线 `cf79f92abee2ff5fd4fdcc1a124129a9773805b8`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

把 (expression, operator) 二元组直接转字符串写入 SQL，没有解包、解析表达式及生成 WITH 运算符，PostgreSQL 建表发生 SyntaxError。失败路径未进入 compiler.compile；尚未执行的 quote_value 疑点不计数。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3ada92f28b4c/runs/1792808740822426713_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3ada92f28b4c/runs/1792808749570223558_generated/test.log)|

## 其他错误

- 把 (expression, operator) 二元组直接转字符串写入 SQL，没有解包、解析表达式及生成 WITH 运算符，PostgreSQL 建表发生 SyntaxError。失败路径未进入 compiler.compile；尚未执行的 quote_value 疑点不计数。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
