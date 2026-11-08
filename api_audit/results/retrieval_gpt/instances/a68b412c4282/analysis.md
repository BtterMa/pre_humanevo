# 第 145 条：a68b412c4282

项目 `django/django`；函数 `async def aiterator(self, chunk_size=2000)`。

历史基线 `27aa7035f57f0db30b6632e4274e18b430906799`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

调用 QuerySet 上不存在的 _aiterator，未使用该版本提供的可异步迭代实现。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/runs/1792810530686476745_gold/test.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/runs/1792810531840861766_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

调用 QuerySet 上不存在的 _aiterator，未使用该版本提供的可异步迭代实现。

API：`QuerySet._iterable_class`。

iterable_api_only 消除接口异常后仅剩错误消息差异；iterable_and_message 使同样23项测试通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/generated.py)。

- 第 12 行：`async for item in self._aiterator(use_chunked_fetch, chunk_size):`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[iterable_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/iterable_api_only.py)|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/batch_iterable_api_only.log)|
|[iterable_and_message](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/iterable_and_message.py)|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a68b412c4282/batch_iterable_and_message.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
