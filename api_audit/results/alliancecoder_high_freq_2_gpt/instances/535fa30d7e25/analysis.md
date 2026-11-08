# 第22条：535fa30d7e25

项目 `astropy/astropy`；函数 `def read_html_table(filename, index=None, *, move_to_meta=False, cosmology=None, latex_names=True, **kwargs)`。

历史基线 `c660b079b6472920662ca4a0c731751a0342448c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

没有把 LaTeX 列名映射回参数名，导致 from_table 报未使用参数；还遗漏单位启用上下文和 format 验证。没有传不支持的关键字，API 调用本身可用，当前是输入预处理功能遗漏。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|344|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/535fa30d7e25/runs/1792819935040228734_gold/test.log)|
|generated|1|312|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/535fa30d7e25/runs/1792819942861126335_generated/test.log)|

## 其他错误

- 没有把 LaTeX 列名映射回参数名，导致 from_table 报未使用参数；还遗漏单位启用上下文和 format 验证。没有传不支持的关键字，API 调用本身可用，当前是输入预处理功能遗漏。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
