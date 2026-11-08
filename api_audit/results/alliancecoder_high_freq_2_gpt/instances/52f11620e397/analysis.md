# 第163条：52f11620e397

项目 `sympy/sympy`；函数 `def _convert_bodies(self)`。

历史基线 `391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

Body 的 frame 不表示它一定是刚体；在非刚体 Body 上读取惯量接口，访问未初始化 _inertia。只改用 is_rigidbody 前提后原测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792820288094396364_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792820292429721749_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

没有满足惯量接口的刚体前置条件。

API：`Body.is_rigidbody / inertia`。

body_kind_guard 保留 RigidBody 构造及其他代码，仅改判别条件，10项项目测试通过。body_inertia_precondition 是未改变代码的无效早期实验，不作因果证据。

[历史 API 定义与可用性](contract_evidence.json)。

- 第6行：`if getattr(body, 'frame', None) is None:`
- 第12行：`body.mass, body.inertia)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[body_inertia_precondition](body_inertia_precondition.py)（未改代码，不作修复证据）|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792821822881822736_body_inertia_precondition/test.log)|
|[body_kind_guard](body_kind_guard.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792821987407415998_body_kind_guard/test.log)|
|[body_and_inertia_argument](body_and_inertia_argument.py)|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792821993605537475_body_and_inertia_argument/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
