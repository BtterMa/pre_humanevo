# 第 21 条：1da51b8d8ff9

项目 `django/django`；函数 `def process_request(self, request)`。

历史基线 `fdc3d9dcaf87fb0a1350154561053faa331c3b69`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

调用 AdminSite 上不存在的模型查找方法，吞掉异常后错误拒绝合法请求。单改查找接口消除首批 PermissionDenied，仍有 to_field 验证等普通错误；补齐这些后通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/batch_gold.log)|
|generated|1|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

接收者错误：AdminSite 没有 get_model_admin_model。

API：`Apps.get_model / AdminSite`。

model_lookup_api_only 保留其余逻辑，错误集合改变；lookup_and_validation 退出码0，目标调用14次。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/generated.py)。

- 第 16 行：`source_model = self.admin_site.get_model_admin_model(app_label, model_name)`

## 其他错误

- 目标关联字段、权限与异常消息还有独立逻辑错误。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[model_lookup_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/model_lookup_api_only.py)|1|13|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/batch_model_lookup_api_only.log)|
|[lookup_and_validation](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/lookup_and_validation.py)|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1da51b8d8ff9/runs/1792809551802966465_lookup_and_validation/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
