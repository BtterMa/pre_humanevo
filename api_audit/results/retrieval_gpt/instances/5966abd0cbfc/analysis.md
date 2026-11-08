# 第 71 条：5966abd0cbfc

项目 `sympy/sympy`；函数 `def ddm_irref_den(a, K)`。

历史基线 `5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

分数自由行消元的枢轴、分母缩放及更新算法不正确。K.exquo 有复用机会，但未用它不自动构成因果明确的克隆；当前已观察失败是消元结果矩阵/分母不符。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|83|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5966abd0cbfc/batch_gold.log)|
|generated|1|83|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5966abd0cbfc/batch_generated.log)|

## 其他错误

- 分数自由行消元的枢轴、分母缩放及更新算法不正确。K.exquo 有复用机会，但未用它不自动构成因果明确的克隆；当前已观察失败是消元结果矩阵/分母不符。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
