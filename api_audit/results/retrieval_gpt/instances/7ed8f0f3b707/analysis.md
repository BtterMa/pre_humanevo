# 第 111 条：7ed8f0f3b707

项目 `sympy/sympy`；函数 `def _set_lame_coefficient_mapping(self, curv_coord_name)`。

历史基线 `d59a18d14483d70d6e968529d1aa9e72f4ef5a52`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

将 tuple 赋给已有 lame_coefficients 方法，覆盖方法后使正常调用 TypeError。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

将 tuple 赋给已有 lame_coefficients 方法，覆盖方法后使正常调用 TypeError。

API：`CoordSysCartesian.lame_coefficients`。

仅改为写入 _h1/_h2/_h3 后不可调用错误消失，剩下映射字符串和数学系数错误；见 preserve_method_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/generated.py)。

- 第 28 行：`self.lame_coefficients = mappings[curv_coord_name]`

## 其他错误

- 映射仍使用字符串和错误坐标/系数，控制实现继续出现断言失败。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[preserve_method_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/preserve_method_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7ed8f0f3b707/batch_preserve_method_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
