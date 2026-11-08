# 第12条：6b51d431df5d

项目 `astropy/astropy`；函数 `def broadcast_arrays(*args, subok=True)`。

历史基线 `c1942395eef233d9c60e19fc523fa24c320bd672` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

首先在 NumPy.broadcast_arrays 与 Astropy hook 之间递归；后面的 Distribution(copy=False) 关键字也不受项目构造器支持，但尚未执行到且未局部验证。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6b51d431df5d/runs/1792819910173268203_gold/test.log)|
|generated|1|319|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6b51d431df5d/runs/1792819912384117776_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / suspected

copy=False 是项目构造器不支持的关键字，当前被递归屏蔽。

API：`Distribution.__new__`。

原测试观察到 RecursionError；没有把仅静态可见的后续构造器问题计为 confirmed。

[历史 API 定义与可用性](contract_evidence.json)。

- 第26行：`else a.__class__(a.distribution, copy=False)`
- 第28行：`else NdarrayDistribution(a.distribution, copy=False)`

## 其他错误

- 直接在已注册的 helper 内调用同一 NumPy 函数造成递归，且 helper 返回协议错误。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
