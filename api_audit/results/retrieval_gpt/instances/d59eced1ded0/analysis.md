# 第 172 条：d59eced1ded0

项目 `django/django`；函数 `def normalize_choices(value, *, depth=0)`。

历史基线 `1ac397674b2f64d48e66502a20b9d9ca6bfb579a`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

先 callable(value) 错把 ChoicesMeta 当普通零参函数；另可能绕过 CallableChoiceIterator 的延迟语义。局部改枚举分派和惰性包装后仍在项目系统检查处失败，尚不能完成因果隔离。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2416|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/batch_gold.log)|
|generated|1|116|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / suspected

提前计算 choices callable，疑似重写并破坏项目迭代器惰性协议。

API：`CallableChoiceIterator`。

choices_enum_dispatch/choices_lazy_api 仍有 SystemCheckError；不可仅凭未使用迭代器就计克隆。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/generated.py)。

- 第 8 行：`if callable(value):`
- 第 9 行：`return normalize_choices(value(), depth=depth + 1)`

## 其他错误

- ChoicesMeta 的 callable 分派次序、嵌套 depth 及空值表示错误。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[choices_enum_dispatch](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/choices_enum_dispatch.py)|1|1650|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/runs/1792809569548228526_choices_enum_dispatch/test.log)|
|[choices_lazy_api](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/choices_lazy_api.py)|1|1650|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d59eced1ded0/runs/1792809571084884705_choices_lazy_api/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
