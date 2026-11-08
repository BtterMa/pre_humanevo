# 第170条：70260742c295

项目 `sympy/sympy`；函数 `def schur_partition(n)`。

历史基线 `cd86e3c3335a7f43379185c239619c576522ef4a` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

Schur 分拆的硬编码界和贪心算法不符合历史断言；既有辅助函数可复用，不足以证明重写部分造成何种独立 API 克隆。参考分拆本身有历史语义局限，本项仅确认测试行为差异。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|10|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/runs/1792820326288123455_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/runs/1792820328603547314_generated/test.log)|

## 其他错误

- Schur 分拆的硬编码界和贪心算法不符合历史断言；既有辅助函数可复用，不足以证明重写部分造成何种独立 API 克隆。参考分拆本身有历史语义局限，本项仅确认测试行为差异。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
