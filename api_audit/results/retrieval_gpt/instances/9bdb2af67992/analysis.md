# 第 138 条：9bdb2af67992

项目 `marshmallow-code/marshmallow`；函数 `def from_dict(cls, fields: typing.Dict[str, ma_fields.Field], *, name: str = "GeneratedSchema") -> typing.Type["Schema"]`。

历史基线 `51238065d87d788532e50894ea52dafee1c97753`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

动态 Schema 类没有设置 Meta.register=False，导致被注册；type 为内置接口，此处是选项配置遗漏。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_gold.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_generated.log)|

## 其他错误

- 动态 Schema 类没有设置 Meta.register=False，导致被注册；type 为内置接口，此处是选项配置遗漏。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
