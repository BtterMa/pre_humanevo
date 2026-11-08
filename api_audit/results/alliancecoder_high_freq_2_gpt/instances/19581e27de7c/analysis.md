# 第9条：19581e27de7c

项目 `astropy/astropy`；函数 `def __array_function__(self, function, types, args, kwargs)`。

历史基线 `c1942395eef233d9c60e19fc523fa24c320bd672` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

直接把 NumPy 函数分派到 self 重入 hook；排除默认分支自递归后，手写适配仍不满足 Distribution helper 协议。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/19581e27de7c/runs/1792819903686036029_gold/test.log)|
|generated|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/19581e27de7c/runs/1792819906019262250_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工数组函数适配绕过注册转换器及分布结果封装。

API：`FUNCTION_HELPERS / Distribution._result_as_distribution`。

fallback_super_only 仍失败；helper_and_super 保留其他分支，仅增加注册 helper 路径后原测试通过（24次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第67行：`array_like = getattr(self, "distribution", None)`
- 第69行：`array_like = getattr(self, "value", None)`
- 第71行：`array_like = self`
- 第73行：`supported_reductions = {`
- 第90行：`if fn_name in supported_reductions:`
- 第95行：`return function(*args, **kwargs)`

## 其他错误

- 默认分支直接调用正在分派的 NumPy 函数造成递归/超时。registered_helper_branch 单独仍超时，不能作为通过证据。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[registered_helper_branch](registered_helper_branch.py)|124|None|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/19581e27de7c/runs/1792820208885823504_registered_helper_branch/test.log)|
|[fallback_super_only](fallback_super_only.py)|1|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/19581e27de7c/runs/1792820381464618089_fallback_super_only/test.log)|
|[helper_and_super](helper_and_super.py)|0|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/19581e27de7c/runs/1792820382370998019_helper_and_super/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
