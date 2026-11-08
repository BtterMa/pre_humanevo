# 第 143 条：a512db2741cd

项目 `sympy/sympy`；函数 `def __truediv__(A, lamda)`。

历史基线 `c80194d7a9bdace718a40147af6e2b5e45630d59`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

A/lamda 再次调用当前目标函数并无限递归；与普通直接递归错误的分类边界需复核。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a512db2741cd/batch_gold.log)|
|generated|1|988|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a512db2741cd/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / suspected

A/lamda 再次调用当前目标函数并无限递归；与普通直接递归错误的分类边界需复核。

API：`DomainMatrix.__truediv__`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a512db2741cd/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a512db2741cd/generated.py)。

- 第 20 行：`return A / lamda`

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
