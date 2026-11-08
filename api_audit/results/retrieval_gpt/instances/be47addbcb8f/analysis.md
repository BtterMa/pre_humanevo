# 第 158 条：be47addbcb8f

项目 `mwaskom/seaborn`；函数 `def _get_support(self, data: DataFrame, orient: str) -> ndarray`。

历史基线 `bf4695466d742f301f361b8d0c8168c5c4bdf889`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手写固定/近似带宽计算代替 KDE 拟合接口，忽略拟合协方差与带宽调整，支持区间错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_gold.log)|
|generated|1|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手写固定/近似带宽计算代替 KDE 拟合接口，忽略拟合协方差与带宽调整，支持区间错误。

API：`KDE._fit`。

bandwidth_api_only 修复 cut 失败，剩 gridsize=None；补齐无网格分支后相同27项测试通过；见 bandwidth_and_no_grid。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/generated.py)。

- 第 1 行：`def _get_support(self, data: DataFrame, orient: str) -> ndarray:`

## 其他错误

- gridsize=None 应直接返回原始支持点，生成代码尝试 int(None)。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[bandwidth_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/bandwidth_api_only.py)|1|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_bandwidth_api_only.log)|
|[bandwidth_and_no_grid](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/bandwidth_and_no_grid.py)|0|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_bandwidth_and_no_grid.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
