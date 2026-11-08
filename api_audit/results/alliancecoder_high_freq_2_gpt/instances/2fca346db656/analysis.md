# 第51条：2fca346db656

项目 `django/django`；函数 `def prepare_join_on_clause(self, lhs_table, lhs_field, rhs_table, rhs_field)`。

历史基线 `594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

依次证实两个项目接口错误；修正后仍返回字符串，未满足调用方表达式协议，完整归因尚未完成。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/runs/1792820033254567928_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/runs/1792820035494857586_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

将 Field 对象传给要求标识符字符串的 quote_name。

API：`DatabaseOperations.quote_name`。

join_field_names_only 改为 .column 后该错误消失，转入下一不存在接口。

[历史 API 定义与可用性](contract_evidence.json)。

- 第2行：`lhs_expr = self.quote_name(lhs_table) + "." + self.quote_name(lhs_field)`
- 第3行：`rhs_expr = self.quote_name(rhs_table) + "." + self.quote_name(rhs_field)`
### 2. api_misuse / confirmed

调用后端没有的 _get_column_type。

API：`Field.db_type / DatabaseOperations._get_column_type`。

join_types_api 用 Field.db_type 替换这两处，消除接口异常，继续暴露 str.as_sql。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`lhs_type = self._get_column_type(lhs_table, lhs_field)`
- 第6行：`rhs_type = self._get_column_type(rhs_table, rhs_field)`

## 其他错误

- 结果不是 Col/Cast 表达式，后续 SQL 协议错误尚未全部隔离。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[join_field_names_only](join_field_names_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/runs/1792820747771973604_join_field_names_only/test.log)|
|[join_types_api](join_types_api.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/runs/1792820750104516751_join_types_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
