# 第 106 条：7902699be42c

项目 `astropy/astropy`；函数 `def get_n_samples(*arrays)`。

历史基线 `e6ff15a68bdd7a0464f801991a616bed7d4d1207`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

将 n_samples 数值属性当成方法，以 callable 判断和调用，拒绝合法 Distribution。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_gold.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

将 n_samples 数值属性当成方法，以 callable 判断和调用，拒绝合法 Distribution。

API：`Distribution.n_samples`。

只修正分布类型判断和属性读取，相同项目测试通过；见 samples_property_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/generated.py)。

- 第 1 行：`def get_n_samples(*arrays):`
- 第 3 行：`Get n_samples from the first Distribution amount arrays.`
- 第 4 行：`The logic of getting ``n_samples`` from the first |Distribution| is that`
- 第 6 行：`have the same ``n_samples``.`
- 第 11 行：`Arrays to extract n_samples from.`
- 第 24 行：`if hasattr(arr, "n_samples") and callable(getattr(arr, "n_samples")):`
- 第 25 行：`return arr.n_samples()`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[samples_property_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/samples_property_only.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_samples_property_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
