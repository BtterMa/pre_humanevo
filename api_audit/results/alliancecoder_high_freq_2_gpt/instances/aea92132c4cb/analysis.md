# 第37条：aea92132c4cb

项目 `django/django`；函数 `def _create_index_sql(self, model, fields, *, name=None, suffix='', using='',db_tablespace=None, col_suffixes=(), sql=None, opclasses=(),condition=None, concurrently=False,):`。

历史基线 `9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

手工构造 DDL Statement 重复父类 _create_index_sql，漏掉模板要求的 condition 参数。先补导入仍 KeyError，再仅替换构造片段为父类 API 后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/runs/1792819997363638488_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/runs/1792820002607225997_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工 DDL 组装遗漏模板替换条件。

API：`BaseDatabaseSchemaEditor._create_index_sql`。

index_ddl_imports_only：KeyError condition；parent_index_builder：保留前处理和相同 sql，退出码0，44次调用。

[历史 API 定义与可用性](contract_evidence.json)。

- 第22行：`return Statement(`
- 第28行：`extra=tablespace_sql + condition_sql,`

## 其他错误

- 原始 Statement/Table 名称没有导入。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[index_ddl_imports_only](index_ddl_imports_only.py)|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/runs/1792820214163760650_index_ddl_imports_only/test.log)|
|[parent_index_builder](parent_index_builder.py)|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/runs/1792820216139649248_parent_index_builder/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
