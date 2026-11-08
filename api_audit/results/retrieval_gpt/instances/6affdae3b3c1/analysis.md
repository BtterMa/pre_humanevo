# 第 90 条：6affdae3b3c1

项目 `pvlib/pvlib-python`；函数 `def complete_irradiance(solar_zenith,ghi=None,dhi=None,dni=None,dni_clear=None)`。

历史基线 `dd6062afdf86ac113ac53d7a493710f5c79b8935`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

DataFrame 强制使用 solar_zenith.index，破坏期望的时间索引频率元数据；只去掉显式 index 参数后原项目测试全部通过。手写 DNI 作为复用候选但不是这次已观察失败的原因。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_generated.log)|

## 其他错误

- DataFrame 强制使用 solar_zenith.index，破坏期望的时间索引频率元数据；只去掉显式 index 参数后原项目测试全部通过。手写 DNI 作为复用候选但不是这次已观察失败的原因。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[dataframe_index_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/dataframe_index_only.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_dataframe_index_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
