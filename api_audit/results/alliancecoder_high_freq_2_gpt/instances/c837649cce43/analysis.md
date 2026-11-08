# 第54条：c837649cce43

项目 `django/django`；函数 `def get_qualify_sql(self)`。

历史基线 `f3f9d03edf17ccfa17263c7efa0b1350d1ac9278` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

在 get_qualify_sql 内再次调用当前编译器 as_sql，造成调用环；只换成已剥离 QUALIFY 的子查询编译器后递归消失。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|21|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c837649cce43/runs/1792820043564467493_gold/test.log)|
|generated|1|478|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c837649cce43/runs/1792820044507937196_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

重入当前编译器，而非编译独立子查询。

API：`SQLCompiler.as_sql`。

qualify_inner_compiler 后不再 RecursionError，转为 SQL 片段返回类型/语法错误。

[历史 API 定义与可用性](contract_evidence.json)。

- 第6行：`return self.as_sql(self.query.get_compiler(connection=self.connection), self.connection)`

## 其他错误

- 错误传递 as_sql 参数、窗口引用重写和返回片段协议未完成归因。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[qualify_inner_compiler](qualify_inner_compiler.py)|1|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c837649cce43/runs/1792820747772118769_qualify_inner_compiler/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
