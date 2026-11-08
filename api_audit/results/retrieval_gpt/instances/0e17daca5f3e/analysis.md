# 第 9 条：0e17daca5f3e

项目 `django/django`；函数 `def _format_names_with_class(self, cls, objs)`。

历史基线 `bc91f27a86090b4c688b56cd4e37f95eebe6e969`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

以对象全部 __dict__ 作为项目类构造参数，触发不接受 fields_orders 的 TypeError。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|184|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/batch_gold.log)|
|generated|1|26|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

以对象全部 __dict__ 作为项目类构造参数，触发不接受 fields_orders 的 TypeError。

API：`Index.__init__ / Index.clone`。

仅将复制方式改为 obj.clone() 后构造器错误消失，后续暴露名称未插值导致索引冲突；见 batch_copy_api_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/generated.py)。

- 第 6 行：`**getattr(obj, "__dict__", {}),`
- 第 10 行：`if hasattr(obj, "__class__") and hasattr(obj, "__dict__")`

## 其他错误

- 复制修正后仍未格式化 %(app_label)s/%(class)s，占位符名称产生冲突。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[copy_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/copy_api_only.py)|1|62|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0e17daca5f3e/batch_copy_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
