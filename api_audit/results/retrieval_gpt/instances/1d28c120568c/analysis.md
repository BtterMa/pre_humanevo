# 第 20 条：1d28c120568c

项目 `sphinx-doc/sphinx`；函数 `def code_role(name: str, rawtext: str, text: str, lineno: int,inliner: docutils.parsers.rst.states.Inliner,options: Dict = {}, content: List[str] = []) -> Tuple[List[Node], List[system_message]]`。

历史基线 `79d8e4eb3470d2aa804ba75eb418872c4fd21ede`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

options 已带 classes，又显式给 nodes.literal(classes=...)，触发重复关键字 TypeError。nodes.literal 属于第三方 Docutils，本研究不计为 Sphinx 项目内 API 误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1d28c120568c/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1d28c120568c/batch_generated.log)|

## 其他错误

- options 已带 classes，又显式给 nodes.literal(classes=...)，触发重复关键字 TypeError。nodes.literal 属于第三方 Docutils，本研究不计为 Sphinx 项目内 API 误用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
