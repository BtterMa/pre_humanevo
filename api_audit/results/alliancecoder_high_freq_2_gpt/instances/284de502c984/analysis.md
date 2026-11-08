# 第150条：284de502c984

项目 `sympy/sympy`；函数 `def _second_enlargement(H, p, q)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

nilradical_mod_p 是模块函数，而不是 Submodule 方法。改用历史模块接口后转为不受支持的 Submodule 真除法，后续算法尚未归因完成。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|42|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/284de502c984/runs/1792820239334045387_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/284de502c984/runs/1792820244022962710_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

接收者错误：在 Submodule 上调用模块函数。

API：`nilradical_mod_p`。

nilradical_function_receiver 消除 AttributeError，进入 Ip/p 的后续 TypeError。

[历史 API 定义与可用性](contract_evidence.json)。

- 第20行：`Ip = H.nilradical_mod_p(p)`

## 其他错误

- 后续扩大模、饱和和内自同态算法未实现；不能给完整数量。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[nilradical_function_receiver](nilradical_function_receiver.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/284de502c984/runs/1792821813652695009_nilradical_function_receiver/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
