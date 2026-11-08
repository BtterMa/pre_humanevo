# 第 116 条：81b8a03f97e8

项目 `django/django`；函数 `async def asend_robust(self, sender, **named)`。

历史基线 `9a07999aef7958c9b5441e368cd90646d0edc5c9`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

错误地把返回的(sync_receivers,async_receivers)当作单一接收者列表，尝试调用列表。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/runs/1792810530686122708_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/runs/1792810531674251658_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

错误地把返回的(sync_receivers,async_receivers)当作单一接收者列表，尝试调用列表。

API：`Signal._live_receivers`。

只修正接收者返回值解包，相同5项项目测试通过；见 receiver_unpack_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/generated.py)。

- 第 7 行：`live_receivers = self._live_receivers(sender)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[receiver_unpack_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/receiver_unpack_only.py)|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/81b8a03f97e8/batch_receiver_unpack_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
