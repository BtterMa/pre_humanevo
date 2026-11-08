# 第126条：0a5b046d07f6

项目 `mwaskom/seaborn`；函数 `def _percentile(self, data: DataFrame, var: str) -> DataFrame`。

历史基线 `c412ddf1fede5d8882a6c230826c1d8fbbf61911` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把计算指定分位点误写成每条观测的百分位排名，缺少 percentile 列且输出长度错误。NumPy/pandas 计算与数据结构语义错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/runs/1792820190707181046_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/runs/1792820192764568486_generated/test.log)|

## 其他错误

- 把计算指定分位点误写成每条观测的百分位排名，缺少 percentile 列且输出长度错误。NumPy/pandas 计算与数据结构语义错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
