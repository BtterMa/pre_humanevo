# 第139条：a512db2741cd

项目 `sympy/sympy`；函数 `def __truediv__(A, lamda)`。

历史基线 `c80194d7a9bdace718a40147af6e2b5e45630d59` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

在 DomainMatrix.__truediv__ 内再次执行 A/lamda，重入同一项目运算符。仅换成非递归乘法 API 后递归消失，继续暴露 DomainScalar 处理错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|7|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/runs/1792820215840361964_gold/test.log)|
|generated|1|988|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/runs/1792820217838092900_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

错误重入当前运算符 API。

API：`DomainMatrix.__truediv__ / mul`。

division_nonrecursive_api：RecursionError 消失，变为 int/DomainScalar 的 TypeError。

[历史 API 定义与可用性](contract_evidence.json)。

- 第5行：`return A / lamda`

## 其他错误

- 标量域统一、类型转换与除零处理尚未完整验证。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[division_nonrecursive_api](division_nonrecursive_api.py)|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/runs/1792821811896723006_division_nonrecursive_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
