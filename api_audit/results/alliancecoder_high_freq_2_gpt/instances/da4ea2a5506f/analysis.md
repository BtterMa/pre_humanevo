# 第59条：da4ea2a5506f

项目 `django/django`；函数 `async def _async_generator(self)`。

历史基线 `27aa7035f57f0db30b6632e4274e18b430906799` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

BaseIterable 没有 _generator 方法，应使用其 __iter__ 接口。修正后暴露 asyncio 名称与线程调度的独立问题。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|34|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/runs/1792820056661931348_gold/test.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/runs/1792820057695813876_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

调用不存在的 self._generator。

API：`BaseIterable.__iter__`。

iterator_receiver_only 消除 AttributeError；iterator_and_asyncio_import 继续暴露数据库锁/线程调度问题。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`sync_generator = self._generator()`

## 其他错误

- 缺少 asyncio 导入；to_thread 调度不保持原有 thread-sensitive 迭代上下文。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[iterator_receiver_only](iterator_receiver_only.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/runs/1792820747772238189_iterator_receiver_only/test.log)|
|[iterator_and_asyncio_import](iterator_and_asyncio_import.py)|1|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/runs/1792820749330113687_iterator_and_asyncio_import/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
