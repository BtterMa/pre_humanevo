# 第136条：0fecf9247f3d

项目 `sympy/sympy`；函数 `def _print_Derivative(self, expr)`。

历史基线 `2d700c4b3c0871a26741456787b0555eed9d5546` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把重复求导变量逐个列出，没有输出 Maple 的 x$order 格式。读取 Derivative.variables 本身合法，属于打印语法错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0fecf9247f3d/runs/1792820210065356757_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0fecf9247f3d/runs/1792820212286231015_generated/test.log)|

## 其他错误

- 把重复求导变量逐个列出，没有输出 Maple 的 x$order 格式。读取 Derivative.variables 本身合法，属于打印语法错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
