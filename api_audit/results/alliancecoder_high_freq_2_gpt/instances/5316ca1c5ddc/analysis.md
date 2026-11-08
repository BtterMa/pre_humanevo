# 第77条：5316ca1c5ddc

项目 `django/django`；函数 `def _check_db_default(self, databases=None, **kwargs)`。

历史基线 `599f3e2cda50ab084915ffd08edb5ad6cad61415` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

models.NOT_PROVIDED 的 models 名称不存在；排除后剩 allowed_default、required_db_features 和错误消息检查不符。没有观察到 resolve_expression 的项目参数契约错误，属于字段默认值校验逻辑错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|75|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5316ca1c5ddc/runs/1792820102219653558_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5316ca1c5ddc/runs/1792820103854443293_generated/test.log)|

## 其他错误

- models.NOT_PROVIDED 的 models 名称不存在；排除后剩 allowed_default、required_db_features 和错误消息检查不符。没有观察到 resolve_expression 的项目参数契约错误，属于字段默认值校验逻辑错误。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[default_sentinel_name_only](default_sentinel_name_only.py)|1|75|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5316ca1c5ddc/runs/1792820754691940338_default_sentinel_name_only/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
