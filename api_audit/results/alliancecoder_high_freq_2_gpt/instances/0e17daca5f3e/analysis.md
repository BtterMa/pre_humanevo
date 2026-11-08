# 第48条：0e17daca5f3e

项目 `django/django`；函数 `def _format_names_with_class(self, cls, objs)`。

历史基线 `bc91f27a86090b4c688b56cd4e37f95eebe6e969` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把 Index 对象当成字符串进行 % 插值，Python 运算 TypeError；没有尝试克隆对象或正确设置 name。普通对象类型假设错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|184|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/runs/1792820024911753092_gold/test.log)|
|generated|1|26|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/runs/1792820026020340345_generated/test.log)|

## 其他错误

- 把 Index 对象当成字符串进行 % 插值，Python 运算 TypeError；没有尝试克隆对象或正确设置 name。普通对象类型假设错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
