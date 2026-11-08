# 第187条：83f814f7a92e

项目 `sympy/sympy`；函数 `def cse_release_variables(r, e)`。

历史基线 `eec3dd610b00970d522a90517d1251f87539167c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

返回单个替换列表而非 (replacements, outputs)，且丢失结果符号与释放顺序。free_symbols 接口合法，当前为返回协议/数据流算法错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/83f814f7a92e/runs/1792820399420284065_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/83f814f7a92e/runs/1792820402102967439_generated/test.log)|

## 其他错误

- 返回单个替换列表而非 (replacements, outputs)，且丢失结果符号与释放顺序。free_symbols 接口合法，当前为返回协议/数据流算法错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
