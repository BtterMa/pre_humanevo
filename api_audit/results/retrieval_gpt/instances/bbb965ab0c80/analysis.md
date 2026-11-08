# 第 156 条：bbb965ab0c80

项目 `django/django`；函数 `def clear_restricted_objects_from_queryset(self, model, qs)`。

历史基线 `33eecfa7405ea997669f8edb61c596c3f295c793`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工删除整个模型的限制记录，替代按匹配对象更新限制集合的项目接口，错误清除未匹配限制。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/batch_gold.log)|
|generated|1|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工删除整个模型的限制记录，替代按匹配对象更新限制集合的项目接口，错误清除未匹配限制。

API：`Collector.clear_restricted_objects_from_set`。

只替换删除限制的区域为匹配对象筛选和 clear_restricted_objects_from_set，相同项目测试通过；见 restricted_set_api_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/generated.py)。

- 第 1 行：`def clear_restricted_objects_from_queryset(self, model, qs):`
- 第 6 行：`restricted_objects = getattr(self, "restricted_objects", None)`
- 第 7 行：`if not restricted_objects:`
- 第 17 行：`if hasattr(restricted_objects, "pop"):`
- 第 18 行：`for key in list(restricted_objects.keys()):`
- 第 20 行：`restricted_objects.pop(key, None)`
- 第 21 行：`elif hasattr(restricted_objects, "discard"):`
- 第 22 行：`restricted_objects.discard(model)`
- 第 23 行：`restricted_objects.discard(model_label)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[restricted_set_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/restricted_set_api_only.py)|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bbb965ab0c80/batch_restricted_set_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
