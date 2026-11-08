# 第46条：31489056e091

项目 `django/django`；函数 `def get_fallback_language(self, request)`。

历史基线 `004f985b918d5ea36fbed9b050459dd22edaf396` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

self.settings/self.supported_language_codes 不存在。fallback_names_only 只修配置名称并保留手写分割算法即通过原测试；get_supported_language_variant 虽有复用机会，但当前失败不是重写算法导致，不计克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/runs/1792820022878944883_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/runs/1792820024101211987_generated/test.log)|

## 其他错误

- self.settings/self.supported_language_codes 不存在。fallback_names_only 只修配置名称并保留手写分割算法即通过原测试；get_supported_language_variant 虽有复用机会，但当前失败不是重写算法导致，不计克隆。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[fallback_names_only](fallback_names_only.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/runs/1792820221711013714_fallback_names_only/test.log)|
|[fallback_language_api](fallback_language_api.py)|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/runs/1792820223199980346_fallback_language_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
