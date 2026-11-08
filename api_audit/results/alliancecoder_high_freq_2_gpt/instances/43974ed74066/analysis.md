# 第179条：43974ed74066

项目 `sympy/sympy`；函数 `def __divmod__(self, other)`。

历史基线 `20358ad1d00438592b54451ddd372fd715e29733` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

先排除 real/imag 与历史 x/y 坐标成员不符的问题，手工构造/强制转换操作数仍不能处理受支持的输入。项目 _get_xy 可完成归一化。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/runs/1792820377977819134_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/runs/1792820379993966952_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工高斯数操作数归一化不遵守项目支持与 NotImplemented 协议。

API：`GaussianElement._get_xy`。

gaussian_member_names 仍失败；gaussian_operand_api 仅替换操作数归一化，保留复数商及 round 算法，原测试通过（13次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第17行：`if not isinstance(other, self.__class__):`
- 第18行：`other = self.__class__(other)`

## 其他错误

- 坐标成员名错误；未声称当前测试证明所有浮点精度/舍入边界正确。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[gaussian_member_names](gaussian_member_names.py)|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/runs/1792821846825648622_gaussian_member_names/test.log)|
|[gaussian_operand_api](gaussian_operand_api.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/runs/1792821848693691087_gaussian_operand_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
