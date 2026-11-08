# 第180条：c17edaae86e4

项目 `sympy/sympy`；函数 `def _hprint_Pow(self, expr, rational=False, sqrt='math.sqrt')`。

历史基线 `da4929882a0492492549f8dd5a67f262df1ff142` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `0`；克隆数量 `1`。

把 sqrt 模块名原样拼接进输出，绕过 _module_format 的名称格式及导入登记。只改格式接口消除一项失败，负半次幂分支遗漏独立存在。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|20|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/runs/1792820378760949716_gold/test.log)|
|generated|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/runs/1792820381547800877_generated/test.log)|

## 问题与因果证据

### 1. api_clone / confirmed

手工模块函数名拼接破坏打印器配置/依赖登记协议。

API：`CodePrinter._module_format`。

power_module_format_call 将 test_PythonCodePrinter 从失败变通过；test_sqrt 仍在负半次幂处失败。早期 power_module_format_api 未实际改代码，不作有效对照。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`return '%s(%s)' % (sqrt, self._print(expr.base))`

## 其他错误

- 没有输出负半次幂的倒数 sqrt 形式，普通打印规则遗漏。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[power_module_format_api](power_module_format_api.py)（未改代码，不作修复证据）|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/runs/1792821850394979371_power_module_format_api/test.log)|
|[power_module_format_call](power_module_format_call.py)|1|8|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/runs/1792821987407862853_power_module_format_call/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
