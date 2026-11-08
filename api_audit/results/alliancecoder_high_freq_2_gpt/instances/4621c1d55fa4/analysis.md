# 第181条：4621c1d55fa4

项目 `sympy/sympy`；函数 `def excenters(self)`。

历史基线 `2a4ce49fb5cc81c4529584318f008bf5b1652640` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

旁心坐标括号和侧边/顶点对应与历史测试断言不同。Point 构造器调用有效，没有项目 API 契约错误。参考公式自身的运算优先级也可疑，本项不把参考当数学正确性证明。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/runs/1792820382882185631_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/runs/1792820437885795244_generated/test.log)|

## 其他错误

- 旁心坐标括号和侧边/顶点对应与历史测试断言不同。Point 构造器调用有效，没有项目 API 契约错误。参考公式自身的运算优先级也可疑，本项不把参考当数学正确性证明。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
