# 第137条：c75de23d89df

项目 `sympy/sympy`；函数 `def plot_contour(*args, **kwargs)`。

历史基线 `b425652464523e13ba3f52c69422b0d1170db36f` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

使用该历史源码中不存在的 plot_factory 与 plot_contour 模块，原测试在导入阶段失败；后续 check_arguments 的新版本调用也有疑点。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/runs/1792820639643725512_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/runs/1792820808050340661_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / suspected

疑似使用其他版本的绘图 API。

API：`plot_factory / check_arguments`。

参考通过后生成 ImportError plot_factory；未通过删除导入/整函数换金标来强行确认后续独立数量。

[历史 API 定义与可用性](contract_evidence.json)。

- 第19行：`from sympy.plotting.plot import check_arguments, plot_factory`
- 第25行：`args = check_arguments(args, 2, 2, **kwargs)`
- 第32行：`plots = plot_factory(*series, **kwargs)`

## 其他错误

- 模块导入/版本名称错误；参数解包与 show 行为仍待验证。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
