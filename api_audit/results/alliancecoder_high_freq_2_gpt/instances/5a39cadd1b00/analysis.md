# 第177条：5a39cadd1b00

项目 `sympy/sympy`；函数 `def fdiff(self, argindex=1)`。

历史基线 `d5d8c1428494774f4b80847c89db21c6bc3bc748` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

肌肉被动力长度曲线 fdiff 被误当作 log 导数 1/x，并遗漏其他参数导数。普通数学错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/runs/1792820371649611013_gold/test.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/runs/1792820377549955154_generated/test.log)|

## 其他错误

- 肌肉被动力长度曲线 fdiff 被误当作 log 导数 1/x，并遗漏其他参数导数。普通数学错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
