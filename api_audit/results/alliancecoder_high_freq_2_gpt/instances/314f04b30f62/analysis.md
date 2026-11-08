# 第197条：314f04b30f62

项目 `sympy/sympy`；函数 `def choose_domain(self, **opts)`。

历史基线 `e27ef417a02e7ec61b234236b1160e054f74dd89` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个独立接口错误：construct_domain 接收到嵌套系数列表；修正后又调用 DomainMatrix 没有的 from_sympy。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/runs/1792820429444083611_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/runs/1792820431952003637_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

参数形状错误，输入应为展平的 SymPy 系数序列。

API：`construct_domain`。

construct_domain_flat_arguments 消除 list.is_Rational，转为 from_sympy 不存在。

[历史 API 定义与可用性](contract_evidence.json)。

- 第4行：`domain, elements = construct_domain(data, **opts)`
### 2. api_misuse / confirmed

使用该类型没有的 from_sympy 重建接口。

API：`DomainMatrix.from_flat_nz`。

construct_domain_and_rebuild 改用保存元数据的 from_flat_nz，原10项测试通过（11次目标调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`return self.from_sympy(elements, domain)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[construct_domain_flat_arguments](construct_domain_flat_arguments.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/runs/1792821903170951967_construct_domain_flat_arguments/test.log)|
|[construct_domain_and_rebuild](construct_domain_and_rebuild.py)|0|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/runs/1792821905924066690_construct_domain_and_rebuild/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
