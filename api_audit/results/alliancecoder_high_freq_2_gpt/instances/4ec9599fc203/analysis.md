# 第17条：4ec9599fc203

项目 `astropy/astropy`；函数 `def get_multi_comps(self, jd1, jd2)`。

历史基线 `d64fc339429487631173fc5f81dd0130cc54fa3d` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

输出缺单位和零值省略，精度硬编码9；component_format_only 保留普通浮点相加，只改格式与 self.precision 即使原测试通过（44次目标调用）。two_sum 是复用候选，没有失败因果。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/runs/1792819919626647056_gold/test.log)|
|generated|1|37|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/runs/1792819922288540930_generated/test.log)|

## 其他错误

- 输出缺单位和零值省略，精度硬编码9；component_format_only 保留普通浮点相加，只改格式与 self.precision 即使原测试通过（44次目标调用）。two_sum 是复用候选，没有失败因果。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[component_format_only](component_format_only.py)|0|44|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/runs/1792820048021116226_component_format_only/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
