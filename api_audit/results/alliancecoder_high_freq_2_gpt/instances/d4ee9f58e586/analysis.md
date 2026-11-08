# 第123条：d4ee9f58e586

项目 `pytest-dev/pytest`；函数 `def _group_contains(self,exc_group: BaseExceptionGroup[BaseException],expected_exception: Union[Type[BaseException], Tuple[Type[BaseException], ...]],match: Union[str, Pattern[str], None],target_depth: Optional[int] = None,current_depth: int = 1,) -> bool:`。

历史基线 `6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

ExceptionInfo 没有 _check_match；仅替换成该版本的异常字符串 API 与正则检查，原测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|18|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/runs/1792820187515797545_gold/test.log)|
|generated|1|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/runs/1792820188406296665_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

调用不存在的项目匹配 helper。

API：`ExceptionInfo._stringify_exception`。

exception_stringify_api：退出码0，16次目标调用；递归深度与其他逻辑未改。

[历史 API 定义与可用性](contract_evidence.json)。

- 第32行：`if self._check_match(exc, match):`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[exception_stringify_api](exception_stringify_api.py)|0|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/runs/1792821205830391288_exception_stringify_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
