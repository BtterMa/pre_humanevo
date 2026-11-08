# 第36条：7a61b53701be

项目 `django/django`；函数 `def database_backwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

排除不存在 self.index 后，remove_index 继续试图删除已经正向移除的索引。只修动作方向为 add_index 即通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7a61b53701be/runs/1792819992303293711_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7a61b53701be/runs/1792819992901613106_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

反向恢复索引时调用删除接口。

API：`SchemaEditor.remove_index / add_index`。

restore_index_lookup_only：索引查找正确后仍失败；restore_index_action：保留其余逻辑，改为 add_index(...concurrently=True) 后通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第8行：`schema_editor.remove_index(from_model, self.index)`
- 第10行：`schema_editor.remove_index(`

## 其他错误

- self.index 属性不存在，需要从目标模型状态查找索引。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[restore_index_lookup_only](restore_index_lookup_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7a61b53701be/runs/1792820213291853587_restore_index_lookup_only/test.log)|
|[restore_index_action](restore_index_action.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7a61b53701be/runs/1792820218424121464_restore_index_action/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
