# 第 52 条：43974ed74066

项目 `sympy/sympy`；函数 `def __divmod__(self, other)`。

历史基线 `20358ad1d00438592b54451ddd372fd715e29733`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

用 Python complex 转换重写项目的高斯数操作数归一化，导致合法 GaussianInteger 操作数被拒绝。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

用 Python complex 转换重写项目的高斯数操作数归一化，导致合法 GaussianInteger 操作数被拒绝。

API：`GaussianElement._get_xy`。

gaussian_coordinates_only 排除坐标字段名错误后仍拒绝 GaussianInteger；gaussian_coercion_api_only 使用 _get_xy 后通过（目标调用13次）。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/generated.py)。

- 第 3 行：`other = complex(other)`

## 其他错误

- 坐标成员名与该版本不符；rounding 变体未证明有额外已执行失败。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[gaussian_coercion_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/gaussian_coercion_api_only.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/runs/1792807871447891319_gaussian_coercion_api_only/test.log)|
|[gaussian_coercion_and_rounding](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/gaussian_coercion_and_rounding.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/runs/1792807871781145401_gaussian_coercion_and_rounding/test.log)|
|[gaussian_coordinates_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/gaussian_coordinates_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/43974ed74066/runs/1792808569642679087_gaussian_coordinates_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
