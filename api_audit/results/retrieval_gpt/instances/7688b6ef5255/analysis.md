# 第 103 条：7688b6ef5255

项目 `django/django`；函数 `def get_group_by_cols(self)`。

历史基线 `f3f9d03edf17ccfa17263c7efa0b1350d1ac9278`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工把 OrderBy 包装节点当作分组列，替代节点自身的分组列投影接口，生成含 DESC 的非法 GROUP BY。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工把 OrderBy 包装节点当作分组列，替代节点自身的分组列投影接口，生成含 DESC 的非法 GROUP BY。

API：`OrderBy.get_group_by_cols`。

仅替换列表推导中的列提取方式为 expr.get_group_by_cols()，相同13项项目测试通过；见 group_columns_api_only。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/generated.py)。

- 第 1 行：`def get_group_by_cols(self):`
- 第 3 行：`return [expr for expr in self.get_source_expressions() if expr is not None]`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[group_columns_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/group_columns_api_only.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7688b6ef5255/batch_group_columns_api_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
