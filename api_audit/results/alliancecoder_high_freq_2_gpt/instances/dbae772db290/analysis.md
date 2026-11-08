# 第121条：dbae772db290

项目 `pytest-dev/pytest`；函数 `def pytest_sessionfinish(session, exitstatus: Union[int, ExitCode])`。

历史基线 `646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a` + 原任务补丁。

状态 `passed_not_further_audited`；完整误用数量 `null`；克隆数量 `null`。

原项目所选测试通过且观察到目标执行；按任务要求不继续深入。不能据此证明不存在潜在 API 缺陷，主计数为 null。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/runs/1792820183464874693_gold/test.log)|
|generated|0|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/runs/1792820184464535961_generated/test.log)|

## 局限

- 原项目所选测试通过且观察到目标执行；按任务要求不继续深入。不能据此证明不存在潜在 API 缺陷，主计数为 null。
- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
