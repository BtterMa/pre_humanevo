# 第134条：1d0ebea552eb

项目 `sympy/sympy`；函数 `def _print_Pow(self, expr, **kwargs)`。

历史基线 `2d700c4b3c0871a26741456787b0555eed9d5546` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

Maple 幂语法用 ** 而非 ^，又引用未定义 rational；根号/矩阵幂格式不符。_print/parenthesize 调用形态合法，属于目标语言格式及名称错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|50|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d0ebea552eb/runs/1792820204180769997_gold/test.log)|
|generated|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d0ebea552eb/runs/1792820206474813408_generated/test.log)|

## 其他错误

- Maple 幂语法用 ** 而非 ^，又引用未定义 rational；根号/矩阵幂格式不符。_print/parenthesize 调用形态合法，属于目标语言格式及名称错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
