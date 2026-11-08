# 第 165 条：c837649cce43

项目 `django/django`；函数 `def get_qualify_sql(self)`。

历史基线 `f3f9d03edf17ccfa17263c7efa0b1350d1ac9278`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

同一个 SQLCompiler.as_sql 会再次进入 get_qualify_sql，导致递归。换成剥离 QUALIFY 的子查询编译器后递归消失，但仍有 SQL 片段类型与列别名问题。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|21|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_gold.log)|
|generated|1|477|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在当前编译器的 QUALIFY 辅助方法内重入当前 as_sql。

API：`SQLCompiler.as_sql`。

inner_compiler_with_import（修正实验所需导入）消除 RecursionError，仍有 str.append 与 SQL 拼接错误。inner_compiler_only 本身 NameError，不能作有效对照。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/generated.py)。

- 第 30 行：`self.as_sql()[0],`
- 第 33 行：`inner_sql, inner_params = self.as_sql()`
- 第 34 行：`return sql.replace(self.as_sql()[0], inner_sql, 1), tuple(inner_params) + params + tuple(qualify_params)`
- 第 35 行：`inner_sql, inner_params = self.as_sql()`
- 第 39 行：`inner_sql, inner_params = self.as_sql()`

## 其他错误

- SQL 返回片段应为列表；窗口表达式重写/列别名处理缺失。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[inner_compiler_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/inner_compiler_only.py)|1|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_inner_compiler_only.log)|
|[inner_compiler_with_import](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/inner_compiler_with_import.py)|1|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/runs/1792807931259852348_inner_compiler_with_import/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
