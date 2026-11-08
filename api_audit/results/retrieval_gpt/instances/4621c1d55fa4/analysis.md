# 第 57 条：4621c1d55fa4

项目 `sympy/sympy`；函数 `def excenters(self)`。

历史基线 `2a4ce49fb5cc81c4529584318f008bf5b1652640`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

默认跳过 slow 的 test_polygon；启用原 slow 测试后参考通过、生成坐标断言失败。差异是旁心坐标表达式/侧边对应的历史行为，不是 Point 构造调用契约错误。参考公式括号本身可疑，不能以参考数学实现为绝对真理。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4621c1d55fa4/runs/1792810042437431303_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4621c1d55fa4/runs/1792810088571174307_generated/test.log)|

## 其他错误

- 与历史测试断言的坐标行为不一致。

## 局限

- 本项仅确认测试行为差异；参考实现的公式优先级疑似存在历史问题，不据此断言生成公式在数学上必然更差。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
