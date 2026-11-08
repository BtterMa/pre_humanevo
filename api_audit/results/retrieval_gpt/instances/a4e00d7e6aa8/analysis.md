# 第 142 条：a4e00d7e6aa8

项目 `sympy/sympy`；函数 `def _build_line_series(*args, **kwargs)`。

历史基线 `73484029c5f8a02da1a6f91419f39c6ed4cfdf57`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

使用未定义的 LineSeries，且把每个绘图参数组错误拆开，未完成正确线系列构造；当前最先观察到普通名称错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a4e00d7e6aa8/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a4e00d7e6aa8/batch_generated.log)|

## 其他错误

- 使用未定义的 LineSeries，且把每个绘图参数组错误拆开，未完成正确线系列构造；当前最先观察到普通名称错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
