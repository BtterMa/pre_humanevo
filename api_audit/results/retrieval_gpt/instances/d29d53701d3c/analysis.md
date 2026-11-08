# 第 168 条：d29d53701d3c

项目 `sympy/sympy`；函数 `def _orient_frames(self)`。

历史基线 `a0fa401b0a3db402a4ad740f14674560aba78f19`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

向要求有效角度序列的定向API传入 None，没有使用默认广义坐标。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/batch_gold.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

向要求有效角度序列的定向API传入 None，没有使用默认广义坐标。

API：`ReferenceFrame.orient_body_fixed / orient_space_fixed`。

先修正错误字段名后观察到 NoneType 不能迭代；再仅补默认角度选择后相同11次目标调用所在测试通过；见 joint_attributes_only、joint_default_angles。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/generated.py)。

- 第 29 行：`child.orient_body_fixed(parent, self.amounts, self.rot_order)`
- 第 31 行：`child.orient_space_fixed(parent, self.amounts, self.rot_order)`

## 其他错误

- rot_type/amounts/rot_order 应取该历史版本的 _rot_type/_amounts/_rot_order。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[joint_attributes_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/joint_attributes_only.py)|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/runs/1792807870220243998_joint_attributes_only/test.log)|
|[joint_default_angles](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/joint_default_angles.py)|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d29d53701d3c/runs/1792807871838931798_joint_default_angles/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
