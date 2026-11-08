# 第 144 条：a665a4592042

项目 `pvlib/pvlib-python`；函数 `def faiman_rad(poa_global, temp_air, wind_speed=1.0, ir_down=None,u0=25.0, u1=6.84, sky_view=1.0, emissivity=0.88)`。

历史基线 `e8da6a5bb699d07219aa847eda9e73ef1cc8d856`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

Faiman辐射公式中下行辐照度的 emissivity 系数错误；调用均为第三方NumPy，归为物理模型计算错误。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_generated.log)|

## 其他错误

- Faiman辐射公式中下行辐照度的 emissivity 系数错误；调用均为第三方NumPy，归为物理模型计算错误。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
