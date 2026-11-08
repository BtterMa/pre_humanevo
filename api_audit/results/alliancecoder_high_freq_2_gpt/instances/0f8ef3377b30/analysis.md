# 第109条：0f8ef3377b30

项目 `pvlib/pvlib-python`；函数 `def schlick(aoi)`。

历史基线 `eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

np.where 后没有恢复 pandas.Series/标量输入类型，数值公式本身与项目一致。返回类型/元数据保留遗漏，NumPy/pandas 不属于项目内部 API。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f8ef3377b30/runs/1792820168136934201_gold/test.log)|
|generated|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f8ef3377b30/runs/1792820170576705171_generated/test.log)|

## 其他错误

- np.where 后没有恢复 pandas.Series/标量输入类型，数值公式本身与项目一致。返回类型/元数据保留遗漏，NumPy/pandas 不属于项目内部 API。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
