# 第190条：fa2b7af0a811

项目 `sympy/sympy`；函数 `def dup_bernoulli(n, K)`。

历史基线 `8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

伯努利数递推采用 B1=+1/2，与目标多项式要求的 -1/2 约定不符，负阶边界也错误。dup_integrate/dup_mul_ground 参数有效，普通数学约定错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|14|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fa2b7af0a811/runs/1792820405646115161_gold/test.log)|
|generated|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fa2b7af0a811/runs/1792820407464386381_generated/test.log)|

## 其他错误

- 伯努利数递推采用 B1=+1/2，与目标多项式要求的 -1/2 约定不符，负阶边界也错误。dup_integrate/dup_mul_ground 参数有效，普通数学约定错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
