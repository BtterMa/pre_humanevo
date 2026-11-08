# 第168条：7045d16ae7f0

项目 `sympy/sympy`；函数 `def _ode_lie_group( s, func, order, match)`。

历史基线 `319769964c4f3fa3839b90f5764709736717e2cd` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

生成函数先缺少 dsolve 导入；公开求解器的输入和层级都不适合内部 Lie 后端。修正为完整 ODE 后，诊断明确观察到公开求解器重入当前目标。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792820304988462684_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792820341202657142_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

内部 Lie 后端调用同一 hint 的公开 dispatcher，输入/层级契约不满足。

API：`dsolve / _ode_lie_group_try_heuristic`。

lie_dispatch_reentry_diagnostic 在第二次活动调用立即报告 AUDIT_PUBLIC_SOLVER_REENTERED_TARGET；lie_heuristic_backend_api 改用历史后端 helper 后该重入消失，仍有用户 infinitesimals 功能未实现。诊断仅观测调用栈，不用于制造通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第18行：`return dsolve(s, func, hint='lie_group', xi=xi, eta=eta)`
- 第19行：`return dsolve(s, func, hint='lie_group')`

## 其他错误

- 未导入 dsolve；s 是导数右端，不能作为完整 ODE；xi/eta 处理不完整。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[lie_solver_import](lie_solver_import.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792821830402433736_lie_solver_import/test.log)|
|[lie_solver_equation_argument](lie_solver_equation_argument.py)|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792821861841662564_lie_solver_equation_argument/test.log)|
|[lie_dispatch_reentry_diagnostic](lie_dispatch_reentry_diagnostic.py)（含诊断）|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792822426430148722_lie_dispatch_reentry_diagnostic/test.log)|
|[lie_heuristic_backend_api](lie_heuristic_backend_api.py)（含诊断）|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7045d16ae7f0/runs/1792822431366627043_lie_heuristic_backend_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 多个同一调用处的契约问题尚未完全拆分；仅报误用下限1，不声称完整数量。
- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
