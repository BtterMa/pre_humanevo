# 第 132 条：96061e92f58e

项目 `django/django`；函数 `def _add_script_prefix(value)`。

历史基线 `580e644f24f1c5ae5b94784fb73a9953a178fd26`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工读取 FORCE_SCRIPT_NAME 代替当前上下文中的脚本前缀接口，忽略 set_script_prefix 设置。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|63|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/batch_gold.log)|
|generated|1|63|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工读取 FORCE_SCRIPT_NAME 代替当前上下文中的脚本前缀接口，忽略 set_script_prefix 设置。

API：`django.urls.get_script_prefix`。

script_prefix_source_only 只修前缀来源，前缀相关失败消失、仍有空路径提前返回失败；script_prefix_api_only 另修空路径后通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/generated.py)。

- 第 19 行：`script_prefix = getattr(settings, 'FORCE_SCRIPT_NAME', '') or ''`

## 其他错误

- 空相对路径提前返回，没有附加上下文前缀。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[script_prefix_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/script_prefix_api_only.py)|0|63|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/batch_script_prefix_api_only.log)|
|[script_prefix_source_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/script_prefix_source_only.py)|1|63|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/96061e92f58e/runs/1792808568692794017_script_prefix_source_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
