# 第 130 条：9400f1b21cb5

项目 `astropy/astropy`；函数 `def _parse_format(cosmo: Any, format: _FormatType, /,) -> Cosmology`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

未解包 _CosmologyWrapper，且 format 布尔值/异常协议处理错误；已有局部实验，仍有失败未归因完成。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|303|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/batch_gold.log)|
|generated|1|140|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / suspected

未解包 _CosmologyWrapper，且 format 布尔值/异常协议处理错误；已有局部实验，仍有失败未归因完成。

API：`Cosmology.from_format`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/generated.py)。

- 第 12 行：`return Cosmology.from_format(cosmo, format=fmt)`

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[unwrap_argument_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/unwrap_argument_only.py)|1|160|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/runs/1792807868142296582_unwrap_argument_only/test.log)|
|[unwrap_and_format_protocol](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/unwrap_and_format_protocol.py)|1|303|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9400f1b21cb5/runs/1792807871558860972_unwrap_and_format_protocol/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
