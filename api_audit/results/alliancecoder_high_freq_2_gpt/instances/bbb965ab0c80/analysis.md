# 第79条：bbb965ab0c80

项目 `django/django`；函数 `def clear_restricted_objects_from_queryset(self, model, qs)`。

历史基线 `33eecfa7405ea997669f8edb61c596c3f295c793` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

手工从 restricted_objects 批量移除对象，把内部按字段分组的 dict 当成 set。用项目已有 set 清理接口替换该区域后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/runs/1792820103786680041_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/runs/1792820108281027743_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工重写限制清理，破坏内部 dict-of-sets 结构。

API：`Collector.clear_restricted_objects_from_set`。

restricted_objects_api 保留 model 守卫，只替换清理区域，原测试通过（17次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`self.restricted_objects[model] = self.restricted_objects[model].difference(qs)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[restricted_objects_api](restricted_objects_api.py)|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/runs/1792820755646696951_restricted_objects_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
