# 第198条：36790ecd55c2

项目 `sympy/sympy`；函数 `def apply_load(self, order, load)`。

历史基线 `68a011f75ec8a2c2edb2f3ee7de2349af0b0d567` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把点载荷直接写到 _loads 顶层，没有维护 point_load 子字典和独立位置映射；边界判断也不符。状态结构/载荷模型错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/runs/1792820429476372361_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/runs/1792820431814851271_generated/test.log)|

## 其他错误

- 把点载荷直接写到 _loads 顶层，没有维护 point_load 子字典和独立位置映射；边界判断也不符。状态结构/载荷模型错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
