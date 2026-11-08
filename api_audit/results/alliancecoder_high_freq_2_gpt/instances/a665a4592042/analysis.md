# 第107条：a665a4592042

项目 `pvlib/pvlib-python`；函数 `def faiman_rad(poa_global, temp_air, wind_speed=1.0, ir_down=None,u0=25.0, u1=6.84, sky_view=1.0, emissivity=0.88)`。

历史基线 `e8da6a5bb699d07219aa847eda9e73ef1cc8d856` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

引入额外线性化辐射散热分母，与项目定义的 Faiman-rad 模型不同；普通数学公式错误。只调用第三方 NumPy，没有已执行的项目 API 误用。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/runs/1792820167569866556_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/runs/1792820170563329719_generated/test.log)|

## 其他错误

- 引入额外线性化辐射散热分母，与项目定义的 Faiman-rad 模型不同；普通数学公式错误。只调用第三方 NumPy，没有已执行的项目 API 误用。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
