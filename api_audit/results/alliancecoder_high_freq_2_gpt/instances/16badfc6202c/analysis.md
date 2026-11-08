# 第195条：16badfc6202c

项目 `sympy/sympy`；函数 `def nullspace_from_rref(A, pivots=None)`。

历史基线 `feb31ed7e161c5389bc614f51040c77c6301fcdf` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

分数自由 RREF 的枢轴不必为1，生成基底却固定自由变量系数为1，测试要求为 pivot_val。A.new 的数据结构/形状有效，普通线性代数算法错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|22|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/runs/1792820418472046027_gold/test.log)|
|generated|1|21|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/runs/1792820423269792530_generated/test.log)|

## 其他错误

- 分数自由 RREF 的枢轴不必为1，生成基底却固定自由变量系数为1，测试要求为 pivot_val。A.new 的数据结构/形状有效，普通线性代数算法错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
