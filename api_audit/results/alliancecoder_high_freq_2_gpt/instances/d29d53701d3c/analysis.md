# 第188条：d29d53701d3c

项目 `sympy/sympy`；函数 `def _orient_frames(self)`。

历史基线 `a0fa401b0a3db402a4ad740f14674560aba78f19` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

先修 rot_type 大小写后，分别证实旋转角度与参考系角色两项 API 误用。两步控制最后使原测试全部通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792820402836801630_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792820414225164663_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

没有提供默认 coordinates，而把 None 作为 BODY/SPACE 旋转角度。

API：`ReferenceFrame.orient`。

joint_rotation_type_only 出现 angles None TypeError；joint_rotation_angles 消除此错误，只余两个姿态断言。

[历史 API 定义与可用性](contract_evidence.json)。

- 第6行：`amounts = self._amounts`
### 2. api_misuse / confirmed

将刚体 frame 当关节 interframe 定向，错误接收者和父参考系角色破坏配置偏置。

API：`Joint.child_interframe / parent_interframe; ReferenceFrame.orient`。

joint_interframes 仅修双方参考系角色，原5项测试通过（11次目标调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第4行：`parent = self._parent.frame`
- 第5行：`child = self._child.frame`

## 其他错误

- rot_type 字符串未按大小写归一化。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[joint_rotation_type_only](joint_rotation_type_only.py)|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792821869847841412_joint_rotation_type_only/test.log)|
|[joint_rotation_angles](joint_rotation_angles.py)|1|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792821872666524390_joint_rotation_angles/test.log)|
|[joint_interframes](joint_interframes.py)|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792821881327443700_joint_interframes/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
