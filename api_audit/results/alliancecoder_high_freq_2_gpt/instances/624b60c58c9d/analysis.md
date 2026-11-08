# 第29条：624b60c58c9d

项目 `django/django`；函数 `def database_forwards(self, app_label, schema_editor, from_state, to_state)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

首先 self.fields 不存在，后面 self.index 也不是 RenameIndex 的属性；手工 remove/add 替代 rename_index 具有复用疑点，但尚未隔离普通状态分支错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/624b60c58c9d/runs/1792819966659000810_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/624b60c58c9d/runs/1792819967895903446_generated/test.log)|

## 问题与因果证据

### 1. api_clone / suspected

手工删建索引是否构成失败型克隆尚缺因果验证。

API：`SchemaEditor.rename_index`。

生成原测试首先失败于不存在的 fields；不能因未调用 rename_index 就确认克隆。

[历史 API 定义与可用性](contract_evidence.json)。

- 第25行：`schema_editor.remove_index(from_model, old_index)`
- 第26行：`schema_editor.add_index(model, self.index)`

## 其他错误

- Named/unnamed 索引状态分支与操作属性不符。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
