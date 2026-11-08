# 第164条：61a229bae1e9

项目 `sympy/sympy`；函数 `def lll_transform(self, delta=0.75)`。

历史基线 `72c0253bda01ee8f04c5766e3e71351902564413` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个独立问题：LLL 的 delta 需要有理域元素；lll_transform 返回两个矩阵，却按单个矩阵调用 to_Matrix。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/runs/1792820294309325722_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/runs/1792820296627688508_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

将 Python float 交给该历史有理域运算接口。

API：`DomainMatrix.lll_transform(delta)`。

lll_delta_type 转换为 QQ 后消除 PythonMPQ/float 比较错误，暴露元组返回处理错误。

[历史 API 定义与可用性](contract_evidence.json)。

- 第2行：`return self.to_DM().lll_transform(delta=delta).to_Matrix()`
### 2. api_misuse / confirmed

把 (basis,transform) 元组当单个 DomainMatrix。

API：`DomainMatrix.lll_transform return protocol`。

lll_tuple_result 只解包返回值并分别 to_Matrix，原 test_lll 通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第2行：`return self.to_DM().lll_transform(delta=delta).to_Matrix()`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[lll_delta_type](lll_delta_type.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/runs/1792821825997197967_lll_delta_type/test.log)|
|[lll_tuple_result](lll_tuple_result.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/runs/1792821828261497120_lll_tuple_result/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
