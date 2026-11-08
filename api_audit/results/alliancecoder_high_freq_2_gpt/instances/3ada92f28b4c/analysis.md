# 第62条：3ada92f28b4c

项目 `django/django`；函数 `def _get_expression_sql(self, compiler, connection, query)`。

历史基线 `cf79f92abee2ff5fd4fdcc1a124129a9773805b8` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个独立错误：把约束当 Expression 读取子节点；随后将未解析的 F/字段名传给 SQL 编译接口。分步修正后只剩漏写 WITH 运算符。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820066222180429_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820068848557176_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

在没有该 Expression 方法的约束接收者上调用。

API：`ExclusionConstraint / get_source_expressions`。

constraint_expression_source 改读取约束二元组后，转为 F/str 没有 as_sql。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`for expr in self.get_source_expressions():`
### 2. api_misuse / confirmed

没有先 resolve_expression，就编译字段名或 F 表达式。

API：`Expression.as_sql / SQLCompiler.compile`。

constraint_expression_resolution 消除 as_sql 属性错误，剩 SQL 缺 WITH 的语法错误；constraint_expression_operator 最终通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`sql, params = expr.as_sql(compiler, connection)`
- 第9行：`sql, params = compiler.compile(expr)`

## 其他错误

- SQL 片段遗漏 WITH operator，普通格式构造错误。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[constraint_expression_source](constraint_expression_source.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820750509300937_constraint_expression_source/test.log)|
|[constraint_expression_resolution](constraint_expression_resolution.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820753238531278_constraint_expression_resolution/test.log)|
|[constraint_expression_operator](constraint_expression_operator.py)|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820755234168309_constraint_expression_operator/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
