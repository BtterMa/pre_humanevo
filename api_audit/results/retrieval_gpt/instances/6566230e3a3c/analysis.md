# 第 83 条：6566230e3a3c

项目 `pvlib/pvlib-python`；函数 `def _calc_delta(dhi, dni_extra, solar_zenith, airmass=None)`。

历史基线 `46851d91bb70e9b5521feb7ec119b057ec3d7f70`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

控制实验中，单独把手写大气质量公式换成 get_relative_airmass 后仍然失败；只增加对已传入 airmass 在 >=90 度时的归一化则全部6项测试通过。失败归因为遗漏边界处理，手写公式只记复用候选，不计已确认API克隆。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_gold.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_generated.log)|

## 其他错误

- 控制实验中，单独把手写大气质量公式换成 get_relative_airmass 后仍然失败；只增加对已传入 airmass 在 >=90 度时的归一化则全部6项测试通过。失败归因为遗漏边界处理，手写公式只记复用候选，不计已确认API克隆。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[airmass_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/airmass_api_only.py)|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_airmass_api_only.log)|
|[airmass_cap_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/airmass_cap_only.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_airmass_cap_only.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
