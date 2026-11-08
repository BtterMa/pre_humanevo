# 第 126 条：8d27ba37c5d8

项目 `pytest-dev/pytest`；函数 `def _resolve_msg_to_reason(func_name: str, reason: str, msg: Optional[str] = None) -> str`。

历史基线 `398783521383e7f0d9897da679e8c12061024f30`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手工格式化/分类弃用警告，绕过 KEYWORD_MSG_ARG.format，输出内置 DeprecationWarning 而非 PytestDeprecationWarning。仅复用格式化 API 后这组警告测试通过；互斥参数校验遗漏另修。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/runs/1792809622346327226_gold/test.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/runs/1792809624469980373_generated/test.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工重写警告模板和类别，破坏项目警告协议。

API：`UnformattedWarning.format / KEYWORD_MSG_ARG`。

typed_warning_api_only 消除3个弃用警告测试失败，剩 fail/skip 同时传 reason,msg 的校验失败；warning_and_argument_guard 原11项测试全部通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/generated.py)。

- 第 6 行：`warnings.warn(`
- 第 8 行：`DeprecationWarning,`

## 其他错误

- 缺少 reason/msg 互斥检查。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[typed_warning_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/typed_warning_api_only.py)|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/runs/1792809787894466717_typed_warning_api_only/test.log)|
|[warning_and_argument_guard](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/warning_and_argument_guard.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8d27ba37c5d8/runs/1792809790587132172_warning_and_argument_guard/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 旧 pytest 与 pluggy1.6 的 teardown 不兼容；已在隔离环境固定 pluggy1.0，使参考实现通过。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
