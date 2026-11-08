# 第7条：7902699be42c

项目 `astropy/astropy`；函数 `def get_n_samples(*arrays)`。

历史基线 `e6ff15a68bdd7a0464f801991a616bed7d4d1207` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

从 Distribution.distribution 取得 ndarray 后，又读取其 n_samples。只修正属性接收者为原 Distribution，原测试通过（15次调用）。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/runs/1792819902959075242_gold/test.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/runs/1792819904928523995_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

误解 distribution 属性返回的原始样本数组，在错误对象上读取项目 n_samples。

API：`Distribution.n_samples / Distribution.distribution`。

distribution_receiver_only：退出码0，保留其他分支不变。

[历史 API 定义与可用性](contract_evidence.json)。

- 第9行：`return array.distribution.n_samples`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[distribution_receiver_only](distribution_receiver_only.py)|0|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/runs/1792820048020563398_distribution_receiver_only/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
