# 第127条：1d28c120568c

项目 `sphinx-doc/sphinx`；函数 `def code_role(name: str, rawtext: str, text: str, lineno: int,inliner: docutils.parsers.rst.states.Inliner,options: Dict = {}, content: List[str] = []) -> Tuple[List[Node], List[system_message]]`。

历史基线 `79d8e4eb3470d2aa804ba75eb418872c4fd21ede` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

从文本冒号猜测代码语言，忽略角色 options 中 language/highlight 设置；当前 Sphinx 输出不匹配。节点操作来自第三方 Docutils，不计内部 API 问题。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/runs/1792820192107572643_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/runs/1792820195415751000_generated/test.log)|

## 其他错误

- 从文本冒号猜测代码语言，忽略角色 options 中 language/highlight 设置；当前 Sphinx 输出不匹配。节点操作来自第三方 Docutils，不计内部 API 问题。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
