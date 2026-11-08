# 第171条：eb3be230bbd2

项目 `sympy/sympy`；函数 `def is_nilpotent_number(n)`。

历史基线 `19ed9ef7c0eb8a6e135ef66289c0cb896d800dee` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

拒绝合法 SymPy Integer/整值数字，并将数论条件的指数配对写反。手工试除分解可以复用 factorint，但该分解本身未证明导致当前失败；记录输入与数学判定错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|12|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/runs/1792820332284118111_gold/test.log)|
|generated|1|5|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/runs/1792820334062874097_generated/test.log)|

## 其他错误

- 拒绝合法 SymPy Integer/整值数字，并将数论条件的指数配对写反。手工试除分解可以复用 factorint，但该分解本身未证明导致当前失败；记录输入与数学判定错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
