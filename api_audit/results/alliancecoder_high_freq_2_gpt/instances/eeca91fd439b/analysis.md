# 第113条：eeca91fd439b

项目 `pvlib/pvlib-python`；函数 `def get_solcast_historic(latitude,longitude,start,api_key,end=None,duration=None,map_variables=True,**kwargs)`。

历史基线 `12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

请求 helper 调用参数字典没有沿用项目查询约定（format/api_key），原 mock 请求不匹配。补齐查询参数后又暴露 DataFrame 未包装 metadata 二元组。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eeca91fd439b/runs/1792820172529354683_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eeca91fd439b/runs/1792820171449689939_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / suspected

参数字典是否构成严格项目 API 契约违反，仍需区分请求约定与过度具体的 mock。

API：`_get_solcast`。

solcast_query_only 消除 NoMockAddress；solcast_query_and_metadata 原测试通过。但未验证真实服务在省略这些查询字段时的兼容行为，保留 suspected。

[历史 API 定义与可用性](contract_evidence.json)。

- 第56行：`return _get_solcast('historic/radiation_and_weather', params, api_key,`

## 其他错误

- 返回值应为 (data, metadata)，不是 helper 的裸 DataFrame。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[solcast_query_only](solcast_query_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eeca91fd439b/runs/1792821197126960897_solcast_query_only/test.log)|
|[solcast_query_and_metadata](solcast_query_and_metadata.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eeca91fd439b/runs/1792821199582873412_solcast_query_and_metadata/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 测试使用项目自带 requests_mock；没有把 mock 请求差异单独等同于已确认 API 误用。
- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
