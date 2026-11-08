# 第 46 条：3e1e967e9b79

项目 `django/django`；函数 `def register_instance_lookup(self, lookup, lookup_name=None)`。

历史基线 `fdf0f625216cc5a70d28a3ac9a41f41935f1827c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在 register_instance_lookup 中调用会分派回自身的 register_lookup，形成递归，实例注册未完成。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/batch_gold.log)|
|generated|1|971|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在 register_instance_lookup 中调用会分派回自身的 register_lookup，形成递归，实例注册未完成。

API：`RegisterLookupMixin.register_lookup`。

仅替换注册操作为实例注册表更新，同样6项项目测试通过；见 batch_instance_registry_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/generated.py)。

- 第 18 行：`self.register_lookup(lookup, lookup_name)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[instance_registry_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/instance_registry_only.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3e1e967e9b79/batch_instance_registry_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
