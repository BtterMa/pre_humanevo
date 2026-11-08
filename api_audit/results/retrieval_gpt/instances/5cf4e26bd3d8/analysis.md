# 第 74 条：5cf4e26bd3d8

项目 `sympy/sympy`；函数 `def ecm(n, B1=10000, B2=100000, max_curve=200, seed=1234)`。

历史基线 `61469dab5e6d864c4f5ad4735067ab86428e66ca`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

启用原有 slow test_ecm 后暴露局部 helper 调用关键字错误。生成函数内部定义 ecm_one_factor(m,_B1,_B2,_max_curve,_seed)，却用 B1 等关键字调用；只改为位置参数，保留手工 Pollard-Rho 实现，原测试通过（10次调用）。该局部 helper 属于生成代码，不是项目 API，故不计误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/runs/1792810042438244799_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/runs/1792810055200129611_generated/test.log)|

## 其他错误

- 生成代码自身局部函数的参数名不匹配。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[local_keyword_names_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/local_keyword_names_only.py)|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/runs/1792810133523810261_local_keyword_names_only/test.log)|
|[local_factor_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/local_factor_api_only.py)|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5cf4e26bd3d8/runs/1792810212596834806_local_factor_api_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
