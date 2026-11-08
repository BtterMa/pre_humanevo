# 第117条：13671077b66a

项目 `pvlib/pvlib-python`；函数 `def orgill_hollands(ghi, zenith, datetime_or_doy, dni_extra=None,min_cos_zenith=0.065, max_zenith=87)`。

历史基线 `cfd6e78235e9eff55308f138d4dfe79317b72299` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把 ghi 转 ndarray 后再判断它是否 Series，永远不返回所需 DataFrame。orgill_output_frame 仅修输出索引类型即通过；clearness_index 的替代不是当前失败必要条件，不计克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/13671077b66a/runs/1792820178440856482_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/13671077b66a/runs/1792820179901091138_generated/test.log)|

## 其他错误

- 把 ghi 转 ndarray 后再判断它是否 Series，永远不返回所需 DataFrame。orgill_output_frame 仅修输出索引类型即通过；clearness_index 的替代不是当前失败必要条件，不计克隆。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[orgill_output_frame](orgill_output_frame.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/13671077b66a/runs/1792821198315577991_orgill_output_frame/test.log)|
|[orgill_clearness_api](orgill_clearness_api.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/13671077b66a/runs/1792821199722622871_orgill_clearness_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
