# 第196条：5966abd0cbfc

项目 `sympy/sympy`；函数 `def ddm_irref_den(a, K)`。

历史基线 `5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

消元的分母和枢轴缩放不正确，普通 / 还引入浮点。K.exquo 可复用但不能修复当前矩阵/分母不一致，不计未经因果证明的 API 克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|83|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/runs/1792820421209558992_gold/test.log)|
|generated|1|83|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/runs/1792820424573952782_generated/test.log)|

## 其他错误

- 消元的分母和枢轴缩放不正确，普通 / 还引入浮点。K.exquo 可复用但不能修复当前矩阵/分母不一致，不计未经因果证明的 API 克隆。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
