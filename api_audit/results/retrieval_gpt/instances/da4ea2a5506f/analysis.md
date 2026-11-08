# 第 178 条：da4ea2a5506f

项目 `django/django`；函数 `async def _async_generator(self)`。

历史基线 `27aa7035f57f0db30b6632e4274e18b430906799`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

读取不存在的 self.generator，并用会把 StopIteration 传入 Future 的分块方式；尚无已确认的项目内API调用错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|0|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/da4ea2a5506f/batch_gold.log)|
|generated|1|0|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/da4ea2a5506f/batch_generated.log)|

## 其他错误

- 读取不存在的 self.generator，并用会把 StopIteration 传入 Future 的分块方式；尚无已确认的项目内API调用错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
