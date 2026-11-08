# 第87条：8241649609f8

项目 `django/django`；函数 `def __xor__(self, other)`。

历史基线 `795da6306a048b18c0158496b0d49e8e4f197a32` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

使用集合差与并集拼 XOR，没有满足 compound query 对切片/排序的前置条件。先归一化输入，再补运算符操作数守卫后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/runs/1792820124872292620_gold/test.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/runs/1792820127062230110_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把当前后端不支持的带 LIMIT/OFFSET/排序的查询送入 compound query。

API：`QuerySet.difference / union`。

xor_setop_preconditions 消除数据库组合查询错误，剩 combined queryset 未被拒绝；xor_and_operand_guard 通过（13次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`return self.difference(other).union(other.difference(self))`

## 其他错误

- 缺少 ^ 运算符对两侧 combined queryset 的守卫；仅缺少一次守卫调用不额外算克隆。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[xor_setop_preconditions](xor_setop_preconditions.py)|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/runs/1792820758766637063_xor_setop_preconditions/test.log)|
|[xor_and_operand_guard](xor_and_operand_guard.py)|0|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/runs/1792820761063066655_xor_and_operand_guard/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
