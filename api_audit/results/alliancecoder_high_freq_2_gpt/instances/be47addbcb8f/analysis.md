# 第125条：be47addbcb8f

项目 `mwaskom/seaborn`；函数 `def _get_support(self, data: DataFrame, orient: str) -> ndarray`。

历史基线 `bf4695466d742f301f361b8d0c8168c5c4bdf889` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

KDE._fit 要求 data 与 orient；生成代码仅传一列 Series，缺少参数。修正后还有带宽与 gridsize=None 处理错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792820190213741007_gold/test.log)|
|generated|1|24|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792820193750729957_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

参数数量/形态不符合项目拟合接口。

API：`KDE._fit`。

kde_fit_arguments 消除缺 orient 的 TypeError；kde_fit_covariance 改读实际拟合协方差，kde_and_no_grid 再加无网格分支后通过31次目标调用。

[历史 API 定义与可用性](contract_evidence.json)。

- 第21行：`bw = self._fit(vals).scotts_factor() * vals.std(ddof=1)`

## 其他错误

- Scotts 因子乘未加权标准差不能代替配置后的拟合协方差；缺 gridsize=None 分支。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[kde_fit_arguments](kde_fit_arguments.py)|1|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792821206687552359_kde_fit_arguments/test.log)|
|[kde_fit_covariance](kde_fit_covariance.py)|1|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792821210093543496_kde_fit_covariance/test.log)|
|[kde_and_no_grid](kde_and_no_grid.py)|0|31|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792821213206933441_kde_and_no_grid/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
