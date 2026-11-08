# 第173条：7559ca4a957c

项目 `sympy/sympy`；函数 `def linear_programming(A, B, C, D = ImmutableMatrix([0]))`。

历史基线 `68022011872a20c27abd047125e5feb8ce3289cc` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

手工单纯形算法错误处理负 RHS 和可行域。先单独修输出列表协议，仍有原 LP 测试失败；再只替换算法核心为历史 _simplex，测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/runs/1792820343228579846_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/runs/1792820345070259948_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工重写单纯形过程，错误改变不等式的可行域。

API：`_simplex`。

simplex_output_lists_only 仍失败；simplex_internal_api 保留矩阵输入转换、参数验证，只替换求解与基变量读取，原测试通过（5次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第23行：`for i in range(m):`
- 第29行：`for i in range(m):`
- 第39行：`basis = [n + i for i in range(m)]`
- 第41行：`def pivot(tableau, r, c):`
- 第70行：`for i in range(m):`
- 第90行：`for i in range(m):`
- 第95行：`for i in range(m):`

## 其他错误

- 原返回 Matrix 而非列表，是独立返回协议错误。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[simplex_output_lists_only](simplex_output_lists_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/runs/1792821843721887399_simplex_output_lists_only/test.log)|
|[simplex_internal_api](simplex_internal_api.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/runs/1792821845167031193_simplex_internal_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
