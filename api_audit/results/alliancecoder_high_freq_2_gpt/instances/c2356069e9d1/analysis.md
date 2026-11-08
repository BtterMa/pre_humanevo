# 第23条：c2356069e9d1

项目 `astropy/astropy`；函数 `def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs)`。

历史基线 `c660b079b6472920662ca4a0c731751a0342448c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

HTML 序列化未清除单位、未把 cosmology 类型写成列，LaTeX 名称算法不匹配 _FORMAT_TABLE；还缺 overwrite 文档。to_format/table.write 接口存在，失败归因于序列化步骤遗漏，不沿用上一轮 unsupported latex_names 参数的误用标签。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|176|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/runs/1792819935270049942_gold/test.log)|
|generated|1|160|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/runs/1792819943180233173_generated/test.log)|

## 其他错误

- HTML 序列化未清除单位、未把 cosmology 类型写成列，LaTeX 名称算法不匹配 _FORMAT_TABLE；还缺 overwrite 文档。to_format/table.write 接口存在，失败归因于序列化步骤遗漏，不沿用上一轮 unsupported latex_names 参数的误用标签。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
