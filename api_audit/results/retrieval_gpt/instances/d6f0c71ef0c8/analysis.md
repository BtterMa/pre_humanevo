# 第 175 条：d6f0c71ef0c8

项目 `pytest-dev/pytest`；函数 `def _force_enable_logging(self, level: Union[int, str], logger_obj: logging.Logger) -> int`。

历史基线 `739408b958f8e5a24de81e17e4cc2d4f34d93991`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

直接改写标准库 logging.manager.disable 没有处理缓存与正确禁用级别；属于标准库接口/日志逻辑问题，超出项目内API误用范围。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6f0c71ef0c8/batch_gold.log)|
|generated|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6f0c71ef0c8/batch_generated.log)|

## 其他错误

- 直接改写标准库 logging.manager.disable 没有处理缓存与正确禁用级别；属于标准库接口/日志逻辑问题，超出项目内API误用范围。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
