# 第199条：67e9c3acebb1

项目 `sympy/sympy`；函数 `def _primitive_root_prime_power_iter(p, e):`。

历史基线 `ee255925dca1ac582644b8c88ebfcf89ef9bcf1f` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

只返回模 p 的基本原根，没有枚举其全部 p^e 提升，输出数量/集合不符。_primitive_root_prime_iter 调用有效，提升枚举算法遗漏。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3498814|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/runs/1792820435269943163_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/runs/1792820549028723398_generated/test.log)|

## 其他错误

- 只返回模 p 的基本原根，没有枚举其全部 p^e 提升，输出数量/集合不符。_primitive_root_prime_iter 调用有效，提升枚举算法遗漏。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
