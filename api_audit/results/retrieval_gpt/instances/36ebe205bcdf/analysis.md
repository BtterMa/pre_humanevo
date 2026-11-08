# 第 39 条：36ebe205bcdf

项目 `pvlib/pvlib-python`；函数 `def louche(ghi, solar_zenith, datetime_or_doy, max_zenith=90)`。

历史基线 `5596be380227cc71ef67fa066683f1edd22606b0`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Louche 模型被写成另一组漫射比例多项式，参考模型的 kb 五次多项式及 DNI 计算被替换。已调用 get_extra_radiation、clearness_index、cosd 的参数合法，失败主要为数学模型错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_generated.log)|

## 其他错误

- Louche 模型被写成另一组漫射比例多项式，参考模型的 kb 五次多项式及 DNI 计算被替换。已调用 get_extra_radiation、clearness_index、cosd 的参数合法，失败主要为数学模型错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
