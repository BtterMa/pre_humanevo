# 第 166 条：cba28b89eb85

项目 `sympy/sympy`；函数 `def fdiff(self, argindex=1)`。

历史基线 `fe44a9396123e7fbfa1401da5e9384ca073272be`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

logaddexp 导数公式错误，并拒绝对第二个参数求导；项目接口 S.One、ArgumentIndexError 的使用本身合法。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/cba28b89eb85/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/cba28b89eb85/batch_generated.log)|

## 其他错误

- logaddexp 导数公式错误，并拒绝对第二个参数求导；项目接口 S.One、ArgumentIndexError 的使用本身合法。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
