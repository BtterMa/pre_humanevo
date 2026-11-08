# 第 100 条：734d0759cdb4

项目 `sympy/sympy`；函数 `def _apply_Dedekind_criterion(T, p)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

把传入的 Poly 当成带 polynomial/poly/minpoly 属性的容器，无法取出多项式；算法也未实现参考的Dedekind判据。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|82|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/734d0759cdb4/batch_gold.log)|
|generated|1|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/734d0759cdb4/batch_generated.log)|

## 其他错误

- 把传入的 Poly 当成带 polynomial/poly/minpoly 属性的容器，无法取出多项式；算法也未实现参考的Dedekind判据。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
