# 第 80 条：6208ef0f7750

项目 `django/django`；函数 `def get_instance_lookups(self)`。

历史基线 `fdf0f625216cc5a70d28a3ac9a41f41935f1827c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

直接读取 class_lookups 字典代替合并继承层级的项目接口，丢失继承查找器。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|65|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/batch_gold.log)|
|generated|1|21|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

直接读取 class_lookups 字典代替合并继承层级的项目接口，丢失继承查找器。

API：`RegisterLookupMixin.get_class_lookups`。

只将一处 getattr 替换为 self.get_class_lookups()，其余合并代码不变，相同6项测试通过；见 batch_class_lookup_api_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/generated.py)。

- 第 3 行：`class_lookups = getattr(self.__class__, "class_lookups", {})`
- 第 5 行：`merged = dict(class_lookups)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[class_lookup_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/class_lookup_api_only.py)|0|65|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6208ef0f7750/batch_class_lookup_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
