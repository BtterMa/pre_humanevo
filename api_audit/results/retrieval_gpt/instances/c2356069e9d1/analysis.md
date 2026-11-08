# 第 161 条：c2356069e9d1

项目 `astropy/astropy`；函数 `def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs)`。

历史基线 `c660b079b6472920662ca4a0c731751a0342448c`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `1`，克隆计数 `0`。

to_table 不接收 latex_names。去掉该参数后进入单位序列化错误；补齐 HTML 列处理后仅剩文档测试。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|176|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/runs/1792808740588622661_gold/test.log)|
|generated|1|160|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/runs/1792808747546847328_generated/test.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

未支持的 latex_names 关键字。

API：`to_table`。

writer_argument_only 消除 unexpected keyword；writer_serialization_options 只剩 docstring overwrite 参数断言，功能测试通过。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/generated.py)。

- 第 6 行：`table = to_table(cosmology, cls=cls, cosmology_in_meta=True, latex_names=latex_names)`

## 其他错误

- cosmology_in_meta 应为 False、单位列无量纲化、LaTeX 重命名遗漏；docstring 缺 overwrite 参数说明。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[writer_argument_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/writer_argument_only.py)|1|160|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/runs/1792809553316350635_writer_argument_only/test.log)|
|[writer_serialization_options](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/writer_serialization_options.py)|1|176|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/runs/1792809591732505838_writer_serialization_options/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
