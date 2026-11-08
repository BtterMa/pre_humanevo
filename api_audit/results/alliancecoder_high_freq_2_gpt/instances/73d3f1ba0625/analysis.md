# 第146条：73d3f1ba0625

项目 `sympy/sympy`；函数 `def lu_solve(a, b)`。

历史基线 `9547fa20eae7f8c9bf475b393e9191b36a9b748c` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `1`。

两个独立问题：调用 DDM 没有的 LUsolve；手工维度检查又误把矩阵列数与 RHS 行数比较，异常协议也不符。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/runs/1792820231622762999_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/runs/1792820231100713959_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

混用普通 Matrix 与 DDM 的求解接口。

API：`DDM.lu / ddm_ilu_solve`。

ddm_lu_api 修正 LU 调用后只剩兼容性检查失败。

[历史 API 定义与可用性](contract_evidence.json)。

- 第25行：`return a.LUsolve(b)`
### 2. api_clone / confirmed

手工兼容性检查没有遵守项目形状/域/异常契约。

API：`DDM._check`。

ddm_lu_and_check 在上一控制基础只改检查为 _check，原测试通过（15次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第23行：`if a.cols != b.rows:`
- 第24行：`raise ValueError("The dimensions of a and b are incompatible for matrix multiplication.")`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[ddm_lu_api](ddm_lu_api.py)|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/runs/1792821811896834288_ddm_lu_api/test.log)|
|[ddm_lu_and_check](ddm_lu_and_check.py)|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/runs/1792821813742255335_ddm_lu_and_check/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
