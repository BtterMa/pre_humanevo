# 第155条：cba28b89eb85

项目 `sympy/sympy`；函数 `def fdiff(self, argindex=1)`。

历史基线 `fe44a9396123e7fbfa1401da5e9384ca073272be` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

logaddexp 的导数误写成参数位移后的原函数，并遗漏第二个参数导数。构造器接受这些参数，失败为数学公式而非构造 API 契约错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/runs/1792820257096372655_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/runs/1792820260951807057_generated/test.log)|

## 其他错误

- logaddexp 的导数误写成参数位移后的原函数，并遗漏第二个参数导数。构造器接受这些参数，失败为数学公式而非构造 API 契约错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
