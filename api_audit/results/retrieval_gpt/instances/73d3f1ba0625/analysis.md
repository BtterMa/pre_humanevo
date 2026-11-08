# 第 101 条：73d3f1ba0625

项目 `sympy/sympy`；函数 `def lu_solve(a, b)`。

历史基线 `9547fa20eae7f8c9bf475b393e9191b36a9b748c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `1`。

两个独立根因：错误求解API接收者，以及有缺陷的手写兼容性检查。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在 DDM 上调用不存在的 LUsolve；该接口属于另一类矩阵。

API：`DDM.LUsolve`。

lu_api_only 修正求解调用后，只剩维度异常类型失败。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/generated.py)。

- 第 13 行：`ValueError`
- 第 21 行：`raise ValueError("The dimensions of a and b are incompatible for solving Ax = b.")`
- 第 22 行：`return a.LUsolve(b)`
### 2. api_clone / confirmed

手写行数检查替代项目的矩阵兼容性检查，抛出 ValueError 而非项目要求的异常。

API：`DDM._check`。

在 lu_api_only 基础上只替换检查为 _check 后，相同项目测试全部通过；见 lu_and_check_api。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/generated.py)。

- 第 13 行：`ValueError`
- 第 21 行：`raise ValueError("The dimensions of a and b are incompatible for solving Ax = b.")`
- 第 22 行：`return a.LUsolve(b)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[lu_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/lu_api_only.py)|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/batch_lu_api_only.log)|
|[lu_and_check_api](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/lu_and_check_api.py)|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/73d3f1ba0625/batch_lu_and_check_api.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
