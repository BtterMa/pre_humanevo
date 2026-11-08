# 第39条：d59eced1ded0

项目 `django/django`；函数 `def normalize_choices(value, *, depth=0)`。

历史基线 `1ac397674b2f64d48e66502a20b9d9ca6bfb579a` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

ChoicesType 在该历史版本不存在，回退后把 Choices 枚举当作零参 callable；还有过早求值及深度边界问题。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2416|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d59eced1ded0/runs/1792820003115088761_gold/test.log)|
|generated|1|114|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d59eced1ded0/runs/1792820004514816392_generated/test.log)|

## 问题与因果证据

### 1. api_clone / suspected

手工处理 callable 是否破坏惰性迭代契约需单独验证。

API：`CallableChoiceIterator`。

当前失败首先是 EnumType.__call__ 缺 value，尚无独立惰性接口对照。

[历史 API 定义与可用性](contract_evidence.json)。

- 第27行：`value = value()`

## 其他错误

- 枚举类别名称错误、None/Promise 和 depth 语义不符。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
