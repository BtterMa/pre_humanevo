# 第183条：f8809aff4d69

项目 `sympy/sympy`；函数 `def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup)`。

历史基线 `4063fa8437fc4319bdbdf1735075a2f9853f4498` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

AssocOpDispatcher 没有 register，真正的注册对象是内部 Dispatcher。仅修正两处接收者后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/runs/1792820383024410004_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/runs/1792820385139316073_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

把内部调度器注册接口猜成外层 register。

API：`Dispatcher.add`。

dispatcher_register_receiver 改为 self._dispatcher.add，原4次调用所在测试通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`self.register(classes, typ, on_ambiguity=on_ambiguity)`
- 第8行：`self.register((classes[1], classes[0]), typ, on_ambiguity=on_ambiguity)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[dispatcher_register_receiver](dispatcher_register_receiver.py)|0|4|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/runs/1792821850219422928_dispatcher_register_receiver/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
