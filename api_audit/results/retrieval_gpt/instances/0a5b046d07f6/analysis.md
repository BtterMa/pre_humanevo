# 第 7 条：0a5b046d07f6

项目 `mwaskom/seaborn`；函数 `def _percentile(self, data: DataFrame, var: str) -> DataFrame`。

历史基线 `c412ddf1fede5d8882a6c230826c1d8fbbf61911`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

生成代码使用未导入的 pd，参考模块仅导入 DataFrame；同时读取不存在的 percentiles 配置而非 k，遗漏 percentile 输出列及 method 处理。pandas/numpy 是第三方接口，没有据此确认项目内API误用或失败型克隆。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0a5b046d07f6/batch_gold.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/0a5b046d07f6/batch_generated.log)|

## 其他错误

- 生成代码使用未导入的 pd，参考模块仅导入 DataFrame；同时读取不存在的 percentiles 配置而非 k，遗漏 percentile 输出列及 method 处理。pandas/numpy 是第三方接口，没有据此确认项目内API误用或失败型克隆。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
