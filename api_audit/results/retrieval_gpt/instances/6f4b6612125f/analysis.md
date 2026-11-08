# 第 95 条：6f4b6612125f

项目 `astropy/astropy`；函数 `def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool=False) -> bool`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在 cosmology_equal 的等价分支调用会重新进入自身的 is_equivalent，异常被捕获后错误返回 False。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|69|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/batch_gold.log)|
|generated|1|4492|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在 cosmology_equal 的等价分支调用会重新进入自身的 is_equivalent，异常被捕获后错误返回 False。

API：`Cosmology.is_equivalent / Cosmology.__equiv__`。

只替换等价分支为 __equiv__ 协议及 NotImplemented 反向分派，相同项目测试通过；见 equivalence_protocol_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/generated.py)。

- 第 1 行：`def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool = False) -> bool:`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[equivalence_protocol_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/equivalence_protocol_only.py)|0|69|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6f4b6612125f/batch_equivalence_protocol_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
