# 第 6 条：093434a3ee9e

项目 `sympy/sympy`；函数 `def _set_linear_velocity(self)`。

历史基线 `514579c655bf22e2af14f0743376ae1d7befe345`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

修正不存在的 _parent_frame/_child_frame 后仍被 _joint_axis 缺失阻断，点速度接口的使用尚未完成独立验证。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / suspected

修正不存在的 _parent_frame/_child_frame 后仍被 _joint_axis 缺失阻断，点速度接口的使用尚未完成独立验证。

API：`Point.vel / set_vel`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/generated.py)。

- 第 9 行：`parent_frame = self._parent_frame`
- 第 15 行：`if parent_point.vel(parent_interframe) == 0:`
- 第 16 行：`parent_point.set_vel(parent_interframe, parent_point.vel(parent_frame))`
- 第 18 行：`if child_point.vel(child_interframe) == 0:`
- 第 19 行：`child_point.set_vel(child_interframe, child_point.vel(child_frame))`
- 第 21 行：`rel_vec = self._joint_axis`
- 第 25 行：`child_point.set_vel(parent_frame, parent_point.vel(parent_frame) + rel_vel)`
- 第 28 行：`if child_point.vel(child_interframe) == 0:`
- 第 29 行：`child_point.set_vel(child_interframe, child_point.vel(parent_frame))`
- 第 31 行：`if parent_point.vel(parent_interframe) == 0:`
- 第 32 行：`parent_point.set_vel(parent_interframe, parent_point.vel(parent_frame))`
- 第 35 行：`if child.masscenter.vel(parent_frame) == 0:`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[existing_frame_attributes_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/existing_frame_attributes_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/093434a3ee9e/runs/1792807872181892624_existing_frame_attributes_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
