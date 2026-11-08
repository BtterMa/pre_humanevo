# 第 190 条：eeca91fd439b

项目 `pvlib/pvlib-python`；函数 `def get_solcast_historic(latitude,longitude,start,api_key,end=None,duration=None,map_variables=True,**kwargs)`。

历史基线 `12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

手工实现 Solcast HTTP 请求、时间索引和变量映射，绕过 _get_solcast/_solcast2pvlib。实际首先将 period 等查询参数错传 requests.get，第三方 TypeError；尚未独立证明项目 helper 替代片段的失败因果。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/runs/1792809535573768211_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/runs/1792809537411861301_generated/test.log)|

## 问题及因果证据

### 1. api_clone / suspected

手工请求及结果转换疑似克隆项目 helper。

API：`_get_solcast; _solcast2pvlib`。

已解决 requests_mock 测试夹具，gold14通过；生成2失败。暂缺局部 helper 替代实验，不计 confirmed。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/generated.py)。

- 第 28 行：`response = requests.get(url, params=params, **kwargs)`
- 第 71 行：`df = df.rename(columns=variable_map)`

## 其他错误

- requests.get 收到非 HTTP 选项 period；URL、参数名称、返回解析也有差异。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
