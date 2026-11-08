# 第 51 条：434c9b5ae514

项目 `django/django`；函数 `def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS)`。

历史基线 `441103a04d1d167dc870eaaf90e3fba974f67c93`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

ExclusionConstraint.expressions 是 (expression, operator) 序列，生成代码把元组本身传入 QuerySet.annotate。解包并将字段名转 F 后 TypeError 消失，仍不实现相邻等排斥运算语义。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/runs/1792808742129670416_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/runs/1792808749632784347_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

传入二元组而非表达式对象。

API：`QuerySet.annotate`。

annotation_expression_arguments_only：TypeError 消失，只剩 test_validate_range_adjacent 没有抛 ValidationError。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/generated.py)。

- 第 47 行：`queryset = queryset.annotate(**{alias: expression})`

## 其他错误

- 排斥运算、条件及错误对象语义未完整隔离。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[annotation_expression_arguments_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/annotation_expression_arguments_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/434c9b5ae514/runs/1792809187304810839_annotation_expression_arguments_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
