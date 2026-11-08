# 第 129 条：922c7954216c

项目 `pvlib/pvlib-python`；函数 `def _prep_inputs_albedo(self, weather)`。

历史基线 `3f397ed44075b01f4ba535750356859195a51b2d`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

将多阵列 weather 当单个字典处理，绕过支持 DataFrame 序列的 _tuple_from_dfs。对照先修输出属性，再只改抽取接口，消除 DataFrame truth-value 异常；缺省回退另处理。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_gold.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手工单表 albedo 抽取不支持多阵列输入。

API：`_tuple_from_dfs`。

albedo_output_only 仍有 DataFrame truth-value 异常；albedo_extraction_api 只剩缺 albedo 的 KeyError；albedo_and_fallback 通过，目标调用6次。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/generated.py)。

- 第 22 行：`if 'albedo' not in weather:`
- 第 25 行：`self.albedo = weather['albedo']`

## 其他错误

- 写 self.albedo 而非 self.results.albedo；缺少系统默认 albedo 回退。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[albedo_output_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/albedo_output_only.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/runs/1792809553830896839_albedo_output_only/test.log)|
|[albedo_extraction_api](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/albedo_extraction_api.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/runs/1792809559286200814_albedo_extraction_api/test.log)|
|[albedo_and_fallback](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/albedo_and_fallback.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/runs/1792809565331569546_albedo_and_fallback/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
