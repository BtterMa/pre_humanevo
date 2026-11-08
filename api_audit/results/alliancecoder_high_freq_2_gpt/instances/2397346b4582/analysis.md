# 第169条：2397346b4582

项目 `sympy/sympy`；函数 `def _get_general_solution(self, *, simplify_flag: bool = True)`。

历史基线 `319769964c4f3fa3839b90f5764709736717e2cd` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个独立误用：在 SingleODESolver 后端重入公开 dsolve；随后 odesimp 的参数角色又错位。分步改为内部后端并修正简化器实参，原测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792820308025469232_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792820344244514414_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

从特定求解器内部再次调用选择该求解器的公开 dispatcher，形成重入。

API：`dsolve / _ode_lie_group`。

lie_reentry_diagnostic 的活动栈确认重入；lie_internal_backend_api 改为现有内部 API 后不再重入，转为 int.args 的简化器错误。

[历史 API 定义与可用性](contract_evidence.json)。

- 第35行：`sol = dsolve(eq, func, hint='lie_group', **kwargs)`
### 2. api_misuse / confirmed

把 solution、func、order 放到需要原 ODE、solution、func 的参数位置。

API：`odesimp`。

lie_internal_and_simplifier_apis 只在上一阶段修正这一调用，原项目测试退出码0；运行期诊断守卫未触发。

[历史 API 定义与可用性](contract_evidence.json)。

- 第46行：`desols = [odesimp(s, func, order, hint='lie_group') for s in desols]`

## 其他错误

- self.r 应为当前版本的 self.r3。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[lie_match_attribute](lie_match_attribute.py)|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792821834624639948_lie_match_attribute/test.log)|
|[lie_public_solver_reentry](lie_public_solver_reentry.py)|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792821944656214182_lie_public_solver_reentry/test.log)|
|[lie_reentry_diagnostic](lie_reentry_diagnostic.py)（含诊断）|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792822426429466014_lie_reentry_diagnostic/test.log)|
|[lie_internal_backend_api](lie_internal_backend_api.py)（含诊断）|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792822430694105048_lie_internal_backend_api/test.log)|
|[lie_internal_and_simplifier_apis](lie_internal_and_simplifier_apis.py)（含诊断）|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792822547152873529_lie_internal_and_simplifier_apis/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
