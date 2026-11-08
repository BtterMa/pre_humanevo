# 第 73 条：5a39cadd1b00

项目 `sympy/sympy`；函数 `def fdiff(self, argindex=1)`。

历史基线 `d5d8c1428494774f4b80847c89db21c6bc3bc748`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

fdiff 将专用肌肉被动力长度曲线当成 log，返回 1/self.args[0]，并遗漏其他参数导数。普通数学公式错误；ArgumentIndexError 作为不支持参数的机制本身没有非法调用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/runs/1792809521183726265_gold/test.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/runs/1792809526950468227_generated/test.log)|

## 其他错误

- fdiff 将专用肌肉被动力长度曲线当成 log，返回 1/self.args[0]，并遗漏其他参数导数。普通数学公式错误；ArgumentIndexError 作为不支持参数的机制本身没有非法调用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
