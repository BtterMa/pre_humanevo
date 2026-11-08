# 第 171 条：d4ee9f58e586

项目 `pytest-dev/pytest`；函数 `def _group_contains(self,exc_group: BaseExceptionGroup[BaseException],expected_exception: Union[Type[BaseException], Tuple[Type[BaseException], ...]],match: Union[str, Pattern[str], None],target_depth: Optional[int] = None,current_depth: int = 1,) -> bool:`。

历史基线 `6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf`；应用 task.json 内 test_patch、patch 后运行。

状态：`passed_not_further_audited`；API 误用计数 `None`，克隆计数 `None`。

选定测试通过且观察到目标函数执行；依任务要求停止深入失败归因，完整 API 数量为 null。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|18|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_gold.log)|
|generated|0|16|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_generated.log)|

## 局限

- 选定测试通过且观察到目标函数执行；依任务要求停止深入失败归因，完整 API 数量为 null。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
