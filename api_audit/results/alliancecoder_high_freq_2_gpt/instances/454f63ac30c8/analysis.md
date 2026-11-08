# 第98条：454f63ac30c8

项目 `django/django`；函数 `def _resolve_output_field(self)`。

历史基线 `61d5e57353bb811df7b5457a1856baee31299429` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

对 Round 使用通用多输入混合类型推断，错误地把精度参数的 IntegerField 算入输出类型；FieldError 名称又未导入。get_source_fields 自身有效，失败来自推断算法而非该 API 契约。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/454f63ac30c8/runs/1792820155881459131_gold/test.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/454f63ac30c8/runs/1792820156960785145_generated/test.log)|

## 其他错误

- 对 Round 使用通用多输入混合类型推断，错误地把精度参数的 IntegerField 算入输出类型；FieldError 名称又未导入。get_source_fields 自身有效，失败来自推断算法而非该 API 契约。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
