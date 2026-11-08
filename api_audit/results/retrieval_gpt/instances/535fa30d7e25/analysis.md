# 第 69 条：535fa30d7e25

项目 `astropy/astropy`；函数 `def read_html_table(filename, index=None, *, move_to_meta=False, cosmology=None, latex_names=True, **kwargs)`。

历史基线 `c660b079b6472920662ca4a0c731751a0342448c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

from_table 没有 latex_names 参数。仅去掉关键字后 TypeError 消失；另加普通列名转换即通过原测试。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|344|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/runs/1792808740588963676_gold/test.log)|
|generated|1|128|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/runs/1792808747699749074_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

向项目转换接口传入未支持的 latex_names 关键字。

API：`from_table`。

reader_argument_only 转为列名映射错误；reader_argument_and_columns 退出码0，目标调用344次。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/generated.py)。

- 第 33 行：`latex_names=latex_names,`

## 其他错误

- LaTeX 列名反向转换缺失；format 选项验证是额外未覆盖风险。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[reader_argument_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/reader_argument_only.py)|1|312|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/runs/1792809552717245433_reader_argument_only/test.log)|
|[reader_argument_and_columns](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/reader_argument_and_columns.py)|0|344|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/runs/1792809559946882032_reader_argument_and_columns/test.log)|
|[reader_validation](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/reader_validation.py)|0|344|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/535fa30d7e25/runs/1792809567453955457_reader_validation/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
