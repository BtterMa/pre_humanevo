# 第124条：d6f0c71ef0c8

项目 `pytest-dev/pytest`；函数 `def _force_enable_logging(self, level: Union[int, str], logger_obj: logging.Logger) -> int`。

历史基线 `739408b958f8e5a24de81e17e4cc2d4f34d93991` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

用 levelno < disable 而不是 logger.isEnabledFor 判定日志开启，遗漏相等边界及无效字符串。logging 属于标准库；本次没有项目 API 调用误用。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/runs/1792820188819172347_gold/test.log)|
|generated|1|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/runs/1792820189659532329_generated/test.log)|

## 其他错误

- 用 levelno < disable 而不是 logger.isEnabledFor 判定日志开启，遗漏相等边界及无效字符串。logging 属于标准库；本次没有项目 API 调用误用。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
