# 第160条：580811fa9526

项目 `sympy/sympy`；函数 `def pdf(self, x)`。

历史基线 `47670c187a2088fef92c540b6525594af7fed435` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把 MatrixGammaDistribution 的密度当多元 Student-t，引用不存在 mu/sigma/dof 和未导入 Matrix。整个概率模型错误，不把未执行到的矩阵方法机械计 API 缺陷。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/runs/1792820281156784643_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/runs/1792820284707383698_generated/test.log)|

## 其他错误

- 把 MatrixGammaDistribution 的密度当多元 Student-t，引用不存在 mu/sigma/dof 和未导入 Matrix。整个概率模型错误，不把未执行到的矩阵方法机械计 API 缺陷。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
