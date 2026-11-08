# 第 159 条：bfa7634640c5

项目 `sympy/sympy`；函数 `def pole_zero_numerical_data(system)`。

历史基线 `4b940337dad8cc133a088192a06238fa3a235dff`；应用 task.json 内 test_patch、patch 后运行。

状态：`unresolved_reference_failure`；API 误用计数 `None`，克隆计数 `None`。

参考 pole_zero、impulse、step、ramp 数值断言本身失败；依赖/数值根因尚未解决，生成函数未在有效参考对照下归因。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|1|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/bfa7634640c5/batch_gold.log)|

## 局限

- 参考 pole_zero、impulse、step、ramp 数值断言本身失败；依赖/数值根因尚未解决，生成函数未在有效参考对照下归因。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
