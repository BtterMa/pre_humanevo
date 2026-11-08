# 第 65 条：4ec9599fc203

项目 `astropy/astropy`；函数 `def get_multi_comps(self, jd1, jd2)`。

历史基线 `d64fc339429487631173fc5f81dd0130cc54fa3d`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

时间分量输出缺单位/零值过滤且硬编码精度9。只修格式与 self.precision，保留普通浮点 jd1+jd2，原测试全部通过（44次调用）。two_sum 虽可提高精度，但当前测试失败不是未用 two_sum 造成，不计克隆。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/batch_gold.log)|
|generated|1|37|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/batch_generated.log)|

## 其他错误

- 输出单位、零值过滤和精度设置错误。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[time_components_format_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/time_components_format_only.py)|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/runs/1792809648938173885_time_components_format_only/test.log)|
|[time_components_compensated_sum](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/time_components_compensated_sum.py)|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4ec9599fc203/runs/1792809651717184208_time_components_compensated_sum/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
