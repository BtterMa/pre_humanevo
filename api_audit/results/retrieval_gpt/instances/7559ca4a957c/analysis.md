# 第 102 条：7559ca4a957c

项目 `sympy/sympy`；函数 `def linear_programming(A, B, C, D = ImmutableMatrix([0]))`。

历史基线 `68022011872a20c27abd047125e5feb8ce3289cc`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手写仅接受非负 B 的单纯形求解，拒绝项目支持的可行线性规划。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手写仅接受非负 B 的单纯形求解，拒绝项目支持的可行线性规划。

API：`sympy.solvers.inequalities._simplex`。

保持输入转换，替换单纯形算法区域为 _simplex 并读取其基变量结果后，同样项目测试通过；见 simplex_api_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/generated.py)。

- 第 43 行：`def pivot(tab, r, c):`
- 第 51 行：`while True:`
- 第 72 行：`tableau = pivot(tableau, row, entering)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[simplex_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/simplex_api_only.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7559ca4a957c/batch_simplex_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
