# 第 176 条：d80eae6e96d1

项目 `pytest-dev/pytest`；函数 `def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]`。

历史基线 `d5dda84ef346b83e0b634a92e00c62a8a10e0061`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

把 NamedExpr.target 传给应保留赋值求值的重写辅助接口，漏掉海象表达式本身的执行。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_gold.log)|
|generated|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

把 NamedExpr.target 传给应保留赋值求值的重写辅助接口，漏掉海象表达式本身的执行。

API：`AssertionRewriter.helper / display`。

只将两处辅助调用参数由 name.target 改为 name，所有同范围11项项目测试通过；见 named_expression_node_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/generated.py)。

- 第 5 行：`inlocs = ast.Compare(ast.Str(name.target.id), [ast.In()], [locs])`
- 第 6 行：`dorepr = self.helper("_should_repr_global_name", name.target)`
- 第 8 行：`expr = ast.IfExp(test, self.display(name.target), ast.Str(name.target.id))`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[named_expression_node_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/named_expression_node_only.py)|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_named_expression_node_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
