# 第82条：434c9b5ae514

项目 `django/django`；函数 `def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS)`。

历史基线 `441103a04d1d167dc870eaaf90e3fba974f67c93` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

排除未导入 FieldError 后，证实在没有条件时把 None 当作 Q 接收者调用 check；加守卫消除接口异常后仍不检查实际排斥冲突。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/runs/1792820113702817744_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/runs/1792820117446084638_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

没有检查可选 condition，就在 None 上调用项目条件检查接口。

API：`Q.check`。

constraint_error_import_only 仍为 NoneType.check；constraint_condition_guard 转为 ValidationError 未抛出。

[历史 API 定义与可用性](contract_evidence.json)。

- 第4行：`if not self.condition.check(against, using=using):`

## 其他错误

- 未导入 FieldError；排斥运算/查询校验整体缺失。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[constraint_error_import_only](constraint_error_import_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/runs/1792820757246427236_constraint_error_import_only/test.log)|
|[constraint_condition_guard](constraint_condition_guard.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/runs/1792820760454192440_constraint_condition_guard/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
