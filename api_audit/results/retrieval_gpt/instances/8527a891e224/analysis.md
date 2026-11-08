# 第 119 条：8527a891e224

项目 `astropy/astropy`；函数 `def _filter_non_finite(self, x, y, z=None)`。

历史基线 `fe3486171d866c758d27470f0100c92f1d4c2f84`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

一维分支返回二元组而非(x,y,None)，并遗漏 AstropyUserWarning 等过滤语义；主要为返回协议和功能遗漏。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_gold.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_generated.log)|

## 其他错误

- 一维分支返回二元组而非(x,y,None)，并遗漏 AstropyUserWarning 等过滤语义；主要为返回协议和功能遗漏。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
