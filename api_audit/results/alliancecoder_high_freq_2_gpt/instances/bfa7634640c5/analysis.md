# 第161条：bfa7634640c5

项目 `sympy/sympy`；函数 `def pole_zero_numerical_data(system)`。

历史基线 `4b940337dad8cc133a088192a06238fa3a235dff` + 原任务补丁。

状态 `unresolved_reference_failure`；完整误用数量 `null`；克隆数量 `null`。

参考的 pole_zero/impulse/step/ramp 数值断言本身失败；没有有效对照，生成缺陷数量未知。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|1|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/runs/1792820285582981897_gold/test.log)|

## 局限

- 参考的 pole_zero/impulse/step/ramp 数值断言本身失败；没有有效对照，生成缺陷数量未知。
- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
