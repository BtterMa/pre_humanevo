# 第135条：210e3b160c35

项目 `sympy/sympy`；函数 `def _get_matrix(self, expr, sparse=False)`。

历史基线 `2d700c4b3c0871a26741456787b0555eed9d5546` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

该历史 Matrix 尚无 todok，稀疏打印器使用了后续版本接口。只改为已有 row_list 后属性错误消失，仍有 Maple 输出格式差异。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|19|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/runs/1792820206754782671_gold/test.log)|
|generated|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/runs/1792820209004812621_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

调用历史接收者不支持的 todok。

API：`SparseMatrix.row_list / Matrix.todok`。

matrix_sparse_api 用 row_list 重建同一字典，接口异常消失；剩打印语法断言，不宣称整个函数通过。

[历史 API 定义与可用性](contract_evidence.json)。

- 第4行：`for k, v in sorted(expr.todok().items(), key=lambda kv: (kv[0][0], kv[0][1]))]`

## 其他错误

- 输出 Python 风格 Matrix/SparseMatrix，而非 Maple storage 构造语法。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[matrix_sparse_api](matrix_sparse_api.py)|1|11|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/runs/1792821811896568117_matrix_sparse_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
