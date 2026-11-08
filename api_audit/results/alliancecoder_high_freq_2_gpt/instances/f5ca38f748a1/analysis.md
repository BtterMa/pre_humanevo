# 第19条：f5ca38f748a1

项目 `astropy/astropy`；函数 `def _comparison_decorator(pyfunc: Callable[..., Any]) -> Callable[..., Any]`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

手写 Cosmology 转换循环绕过 _parse_formats，未处理 format 关键字、广播和转换禁止规则。只替换解析区域后仅剩两个参数数量消息断言。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/runs/1792819927497976788_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/runs/1792819930503842530_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工逐参数转换替代项目统一格式解析。

API：`_parse_formats`。

parse_formats_api_only：格式/转换测试失败消失，只余两个 TypeError 消息文本差异。

[历史 API 定义与可用性](contract_evidence.json)。

- 第20行：`ba = sig.bind_partial(*args, **kwargs)`
- 第27行：`ba.arguments[name] = Cosmology.from_format(val, format=kwargs.get("format", None))`

## 其他错误

- 参数数量异常消息带了多余括号，两个文案测试仍失败。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[parse_formats_api_only](parse_formats_api_only.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/runs/1792820052498073987_parse_formats_api_only/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
