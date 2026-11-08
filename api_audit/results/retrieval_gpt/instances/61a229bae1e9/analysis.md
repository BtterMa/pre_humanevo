# 第 79 条：61a229bae1e9

项目 `sympy/sympy`；函数 `def lll_transform(self, delta=0.75)`。

历史基线 `72c0253bda01ee8f04c5766e3e71351902564413`；应用 task.json 内 test_patch、patch 后运行。

状态：`confirmed_api_issue`；API 误用计数 `2`，克隆计数 `0`。

LLL 混用公共 Matrix 与底层矩阵接口，先调用错误接收者的方法，再将 float delta 交给要求 QQ 元素的底层 LLL。分阶段修改分别暴露下一错误；补上返回 Matrix 封装后原 test_lll 通过。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/batch_gold.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

在 Matrix 上调用仅底层 DomainMatrix 支持的 to_dfm_or_ddm。

API：`DomainMatrix.to_dfm_or_ddm / RepMatrix`。

lll_receiver_only：AttributeError 消失，出现 PythonMPQ/float 比较错误。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/generated.py)。

- 第 21 行：`reduced, transform = self.to_dfm_or_ddm().lll_transform(delta=delta)`
- 第 22 行：`return reduced.to_sdm(), transform.to_sdm()`
### 2. api_misuse / confirmed

绕过 DomainMatrix 的参数转换，将 Python float delta 传入 QQ 算术底层接口。

API：`DDM.lll_transform(delta)`。

lll_receiver_and_delta 加 QQ.from_sympy(_sympify(delta)) 后算法完成，只剩结果类型断言；lll_sparse_results 转回公共 Matrix 后退出码0。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/generated.py)。

- 第 21 行：`reduced, transform = self.to_dfm_or_ddm().lll_transform(delta=delta)`
- 第 22 行：`return reduced.to_sdm(), transform.to_sdm()`

## 其他错误

- 原函数返回 SDM 而不是公共 Matrix；实验中 _fromrep 也需保留稀疏格式不变量。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[lll_receiver_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/lll_receiver_only.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/runs/1792809551803825494_lll_receiver_only/test.log)|
|[lll_receiver_and_results](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/lll_receiver_and_results.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/runs/1792809551447507336_lll_receiver_and_results/test.log)|
|[lll_receiver_and_delta](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/lll_receiver_and_delta.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/runs/1792809648937707444_lll_receiver_and_delta/test.log)|
|[lll_contracts_fixed](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/lll_contracts_fixed.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/runs/1792809650971406533_lll_contracts_fixed/test.log)|
|[lll_sparse_results](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/lll_sparse_results.py)|0|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/61a229bae1e9/runs/1792809787894237960_lll_sparse_results/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
