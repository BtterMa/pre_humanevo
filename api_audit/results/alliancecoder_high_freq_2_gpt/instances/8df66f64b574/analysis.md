# 第186条：8df66f64b574

项目 `sympy/sympy`；函数 `def _set_linear_velocity(self)`。

历史基线 `5794faca9bb071c6075cd43bb91fcabcfc67a677` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

WeldJoint 不是包含 _joints/_system 的多关节系统，首先访问 _joints 失败；实际焊接关节速度关系未实现。未执行到的 v2pt_theory 不计已确认 API 问题。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/runs/1792820393493358402_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/runs/1792820396079507482_generated/test.log)|

## 其他错误

- WeldJoint 不是包含 _joints/_system 的多关节系统，首先访问 _joints 失败；实际焊接关节速度关系未实现。未执行到的 v2pt_theory 不计已确认 API 问题。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
