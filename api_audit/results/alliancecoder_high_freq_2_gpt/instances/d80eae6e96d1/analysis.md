# 第119条：d80eae6e96d1

项目 `pytest-dev/pytest`；函数 `def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]`。

历史基线 `d5dda84ef346b83e0b634a92e00c62a8a10e0061` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

排除不存在 local_names 的静态属性后，调用同类没有的 _should_repr_global_name。改为现有模块函数后当前测试通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/runs/1792820181155379996_gold/test.log)|
|generated|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/runs/1792820183006605885_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把模块级 helper 当成 AssertionRewriter 实例方法。

API：`_should_repr_global_name`。

assertion_locals_placeholder 仅用空集合推进，暴露方法 AttributeError；assertion_global_helper_receiver 修正接收者后通过11项测试。空集合只是诊断占位，非对全部重写场景的功能证明。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`if target_id in self.local_names or self._should_repr_global_name(target_id):`

## 其他错误

- local_names 不存在；运行期变量显示与重写期名称的建模还有未覆盖风险。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[assertion_locals_placeholder](assertion_locals_placeholder.py)（含诊断）|1|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/runs/1792821200892092621_assertion_locals_placeholder/test.log)|
|[assertion_global_helper_receiver](assertion_global_helper_receiver.py)|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/runs/1792821208468103072_assertion_global_helper_receiver/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
