# 第 194 条：f5ca38f748a1

项目 `astropy/astropy`；函数 `def _comparison_decorator(pyfunc: Callable[..., Any]) -> Callable[..., Any]`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `0`，克隆计数 `1`。

手写 cosmology 属性提取替代项目的格式转换解析，未处理 Cosmology-like 输入和 format 参数。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/batch_generated.log)|

## 问题及因果证据

### 1. api_clone / confirmed

手写 cosmology 属性提取替代项目的格式转换解析，未处理 Cosmology-like 输入和 format 参数。

API：`astropy.cosmology.funcs.comparison._parse_formats`。

parse_formats_api_only 消除格式转换失败，仅剩两个参数数量错误消息的文本差异；见 controls.json。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/generated.py)。

- 第 24 行：`return getattr(obj, "cosmology", obj)`

## 其他错误

- 参数数量检查的异常消息与项目测试要求不同；接口替代后仅剩这两项失败。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[parse_formats_api_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/parse_formats_api_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/f5ca38f748a1/runs/1792807868141674928_parse_formats_api_only/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
