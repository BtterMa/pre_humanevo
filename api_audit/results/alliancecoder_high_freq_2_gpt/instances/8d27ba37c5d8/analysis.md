# 第120条：8d27ba37c5d8

项目 `pytest-dev/pytest`；函数 `def _resolve_msg_to_reason(func_name: str, reason: str, msg: Optional[str] = None) -> str`。

历史基线 `398783521383e7f0d9897da679e8c12061024f30` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `1`。

两个独立问题：错误使用 fail 表示调用错误；手工弃用警告重写没有复用项目格式化接口。两条对照分别保留另一错误，合并后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792820182057054832_gold/test.log)|
|generated|1|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792820184581687862_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

将参数使用错误报告成测试断言失败，违反调用方期望的错误协议。

API：`pytest.fail / UsageError`。

usage_error_api 修正错误接口后仅剩警告文本测试；warning_and_usage_apis 最终通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`fail(f"Passing both `reason` and `msg` to {func_name} is not permitted.")`
### 2. api_clone / confirmed

手工警告模板不符合项目统一消息约定。

API：`KEYWORD_MSG_ARG.format / UnformattedWarning.format`。

warning_format_api 消除弃用警告测试失败，仍保留 fail/skip 互斥参数错误；两处修复后原11项测试通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第12行：`PytestDeprecationWarning(`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[warning_format_api](warning_format_api.py)|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792821201090826773_warning_format_api/test.log)|
|[usage_error_api](usage_error_api.py)|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792821203581728727_usage_error_api/test.log)|
|[warning_and_usage_apis](warning_and_usage_apis.py)|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792821206022285920_warning_and_usage_apis/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
