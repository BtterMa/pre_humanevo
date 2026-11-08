# 第111条：922c7954216c

项目 `pvlib/pvlib-python`；函数 `def _prep_inputs_albedo(self, weather)`。

历史基线 `3f397ed44075b01f4ba535750356859195a51b2d` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

手写单表 albedo 抽取不支持多阵列 weather，绕过已有 _tuple_from_dfs。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792820172477317616_gold/test.log)|
|generated|1|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792820174991758224_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

把 weather 序列当作单个 dict 重写列抽取。

API：`_tuple_from_dfs`。

albedo_output_only 排除结果属性位置错误后仍 tuple[str] 失败；albedo_table_api 消除该错误只剩缺省 KeyError；albedo_default_fallback 全部通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第3行：`self.albedo = weather['albedo']`

## 其他错误

- 应写 self.results.albedo；缺少系统默认值回退。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[albedo_output_only](albedo_output_only.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792821190729302703_albedo_output_only/test.log)|
|[albedo_table_api](albedo_table_api.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792821196041193529_albedo_table_api/test.log)|
|[albedo_default_fallback](albedo_default_fallback.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792821201599456504_albedo_default_fallback/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
