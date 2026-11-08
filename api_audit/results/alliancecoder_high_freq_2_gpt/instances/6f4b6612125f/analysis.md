# 第20条：6f4b6612125f

项目 `astropy/astropy`；函数 `def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool=False) -> bool`。

历史基线 `a3c27114b964dd287f078c8d14cd10574ae4fba2` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `2`；克隆数量 `0`。

两个独立协议错误：等价分支调用 is_equivalent 形成到自身的调用环；严格相等分支却使用 __equiv__。分步修改证实两个失败集合，最后通过。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|69|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6f4b6612125f/runs/1792819932838757841_gold/test.log)|
|generated|1|4168|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6f4b6612125f/runs/1792819932607771064_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

在 cosmology_equal 内经 is_equivalent 重入自身，得到错误结果。

API：`Cosmology.is_equivalent / __equiv__`。

equivalence_dispatch_only 修正等价分支后只剩严格相等场景失败。

[历史 API 定义与可用性](contract_evidence.json)。

- 第9行：`return bool(c1.is_equivalent(c2))`
### 2. api_misuse / confirmed

严格相等分支错误调用允许平坦/非平坦等价的协议。

API：`Cosmology.__equiv__ / __eq__`。

equivalence_and_equality 再将该处改为 c1 == c2，原测试通过（69次调用）。

[历史 API 定义与可用性](contract_evidence.json)。

- 第11行：`eq = c1.__equiv__(c2)`

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[equivalence_dispatch_only](equivalence_dispatch_only.py)|1|64|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6f4b6612125f/runs/1792820053104645316_equivalence_dispatch_only/test.log)|
|[equivalence_and_equality](equivalence_and_equality.py)|0|69|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6f4b6612125f/runs/1792820055674789353_equivalence_and_equality/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
