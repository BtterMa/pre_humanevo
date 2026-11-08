# 第175条：8bcbb4c131df

项目 `sympy/sympy`；函数 `def _print_FunctionMatrix(self, expr)`。

历史基线 `a2beda4187ec0d1cbfda74a7bc1d090e86375d87` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

NumPy 打印器应产生 numpy.fromfunction，生成实现却输出符号 FunctionMatrix 构造样式。_print 接口可用，输出表达式/目标语言逻辑错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/runs/1792820352301306599_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/runs/1792820351539314234_generated/test.log)|

## 其他错误

- NumPy 打印器应产生 numpy.fromfunction，生成实现却输出符号 FunctionMatrix 构造样式。_print 接口可用，输出表达式/目标语言逻辑错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
