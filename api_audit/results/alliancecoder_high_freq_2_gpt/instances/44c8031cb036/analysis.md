# 第80条：44c8031cb036

项目 `django/django`；函数 `async def get_response_async(self, request)`。

历史基线 `4652f1f0aa459a7b980441d629648707c32e36bf` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个不存在的异步方法分别使静态资源成功路径和404路径失败；分步修正两处绑定后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/runs/1792820103782318145_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/runs/1792820104782450020_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

调用该历史类没有的 serve_async。

API：`StaticFilesHandlerMixin.serve`。

static_serve_api_only 修为 sync_to_async(self.serve)，成功路径通过，404路径转而失败于下一接口。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`response = await self.serve_async(request)`
### 2. api_misuse / confirmed

调用不存在的实例方法 get_response_for_exception_async。

API：`response_for_exception`。

static_serve_and_exception_apis 用现有响应 API 的异步适配，原测试通过（7次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`response = await self.get_response_for_exception_async(request, exc)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[static_serve_api_only](static_serve_api_only.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/runs/1792820756504302540_static_serve_api_only/test.log)|
|[static_serve_and_exception_apis](static_serve_and_exception_apis.py)|0|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/runs/1792820757867783658_static_serve_and_exception_apis/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
