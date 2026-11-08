# 第 137 条：9b871512327c

项目 `sympy/sympy`；函数 `def _eval_evalf(self, prec)`。

历史基线 `65e7294640461f305921fa36a57b5bdc1ff85eeb`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在内部求值钩子重新调用自身对象的公共 evalf，触发钩子递归。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/batch_gold.log)|
|generated|1|329|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在内部求值钩子重新调用自身对象的公共 evalf，触发钩子递归。

API：`Dyadic.evalf / Dyadic._eval_evalf`。

只把返回表达式改为逐系数数值求值并按精度单位转换重建 Dyadic，同样项目测试通过；见 coefficient_evalf_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/generated.py)。

- 第 3 行：`return self.evalf(prec)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[coefficient_evalf_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/coefficient_evalf_only.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9b871512327c/batch_coefficient_evalf_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
