# 第 179 条：dac53c17c250

项目 `sympy/sympy`；函数 `ef prime_decomp(p, T=None, ZK=None, dK=None, radical=None)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

通过包重导出别名调用当前目标函数，可能形成递归；另外 ZK.field 不存在，完整受控验证尚未完成。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|42|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dac53c17c250/batch_gold.log)|
|generated|1|988|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dac53c17c250/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / suspected

通过包重导出别名调用当前目标函数，可能形成递归；另外 ZK.field 不存在，完整受控验证尚未完成。

API：`sympy.polys.numberfields.prime_decomp`。

源码和原始执行失败见对应实例目录；未满足完整因果验证。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dac53c17c250/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dac53c17c250/generated.py)。

- 第 1 行：`def prime_decomp(p, T=None, ZK=None, dK=None, radical=None):`
- 第 8 行：`from sympy.polys.numberfields import prime_decomp as _sympy_prime_decomp`
- 第 10 行：`raise ImportError("prime_decomp requires SymPy's number field functionality.") from exc`
- 第 28 行：`return _sympy_prime_decomp(p, T=T, ZK=ZK, dK=dK, radical=radical)`

## 局限

- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
