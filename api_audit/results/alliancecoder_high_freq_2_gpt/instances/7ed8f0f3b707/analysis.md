# 第138条：7ed8f0f3b707

项目 `sympy/sympy`；函数 `def _set_lame_coefficient_mapping(self, curv_coord_name)`。

历史基线 `d59a18d14483d70d6e968529d1aa9e72f4ef5a52` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

CoordSysCartesian 并无 _r/_theta，且方法应更新 _h1/_h2/_h3 而非仅返回元组；普通坐标映射与状态更新错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/runs/1792820212104634038_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/runs/1792820213444091034_generated/test.log)|

## 其他错误

- CoordSysCartesian 并无 _r/_theta，且方法应更新 _h1/_h2/_h3 而非仅返回元组；普通坐标映射与状态更新错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
