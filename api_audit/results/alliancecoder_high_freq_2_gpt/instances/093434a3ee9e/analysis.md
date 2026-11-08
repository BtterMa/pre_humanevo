# 第189条：093434a3ee9e

项目 `sympy/sympy`；函数 `def _set_linear_velocity(self)`。

历史基线 `514579c655bf22e2af14f0743376ae1d7befe345` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `1`。

先查询未建立的点位置关系；普通速度符号修正后，又有参考系参数与手工刚体速度传输的独立问题。互补控制表明后两项都必须修正。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792820404489787557_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792820408050545942_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

在 set_pos 建立连接之前查询两点位置。

API：`Point.pos_from`。

joint_position_precondition 消除 No Connecting Path，后续进入速度数值断言。

[历史 API 定义与可用性](contract_evidence.json)。

- 第10行：`rel_pos = child_point.pos_from(parent_point)`
### 2. api_misuse / confirmed

将速度记录在 parent_interframe，却随后按 parent.frame 使用，破坏该项目速度查询上下文。

API：`Point.set_vel / vel`。

joint_velocity_transport_api 只有传输 API 仍失败；joint_reference_frame_and_transport 修为相同父参考系后通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第13行：`child_point.set_vel(parent_interframe, parent_point.vel(parent_interframe) + v_rel)`
### 3. api_clone / confirmed

手工把 child_point 速度复制给 masscenter，遗漏刚体旋转导致的速度项。

API：`Point.v2pt_theory`。

joint_reference_frame_only 已修其他已知条件仍在 masscenter 速度失败；加 v2pt_theory 的 joint_reference_frame_and_transport 原两项测试通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第15行：`child_masscenter.set_vel(parent_frame, child_point.vel(parent_frame))`

## 其他错误

- 将坐标时间导数当作独立广义速度，需单独改用 planar_speeds。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[joint_position_precondition](joint_position_precondition.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792821891940169108_joint_position_precondition/test.log)|
|[joint_parent_velocity](joint_parent_velocity.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792821895900889093_joint_parent_velocity/test.log)|
|[joint_child_velocity](joint_child_velocity.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792821899707093774_joint_child_velocity/test.log)|
|[joint_position_and_speeds](joint_position_and_speeds.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792821987411415324_joint_position_and_speeds/test.log)|
|[joint_velocity_transport_api](joint_velocity_transport_api.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792821992088132152_joint_velocity_transport_api/test.log)|
|[joint_reference_frame_only](joint_reference_frame_only.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792822270862557952_joint_reference_frame_only/test.log)|
|[joint_reference_frame_and_transport](joint_reference_frame_and_transport.py)|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792822272150760689_joint_reference_frame_and_transport/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
