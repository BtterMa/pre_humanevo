# 第 197 条：f8809aff4d69

项目 `sympy/sympy`；函数 `def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup)`。

历史基线 `4063fa8437fc4319bdbdf1735075a2f9853f4498`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在外层 AssocOpDispatcher 上调用不存在的 add，而不是内部 _dispatcher.add。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在外层 AssocOpDispatcher 上调用不存在的 add，而不是内部 _dispatcher.add。

API：`Dispatcher.add`。

只修正两处调用的接收者，相同项目测试通过；见 dispatcher_receiver_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/generated.py)。

- 第 8 行：`self.add((a, b), typ, on_ambiguity=on_ambiguity)`
- 第 9 行：`self.add((b, a), typ, on_ambiguity=on_ambiguity)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[dispatcher_receiver_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/dispatcher_receiver_only.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/batch_dispatcher_receiver_only.log)|
|[dispatcher_and_messages](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/dispatcher_and_messages.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f8809aff4d69/batch_dispatcher_and_messages.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
