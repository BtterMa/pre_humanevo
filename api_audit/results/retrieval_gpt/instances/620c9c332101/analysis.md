# 第 81 条：620c9c332101

项目 `sympy/sympy`；函数 `def _eval_todok(self)`。

历史基线 `63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

在公共矩阵实现中调用仅部分稀疏矩阵提供的 row_list，稠密矩阵上 AttributeError。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在公共矩阵实现中调用仅部分稀疏矩阵提供的 row_list，稠密矩阵上 AttributeError。

API：`SparseMatrix.row_list / Matrix.tolist`。

只替换返回表达式，使用公共 tolist 接口遍历非零项，同样项目测试通过；见 batch_dense_compatible_api_only.log。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/generated.py)。

- 第 18 行：`return {(i, j): v for i, j, v in self.row_list()}`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[dense_compatible_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/dense_compatible_api_only.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_dense_compatible_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
