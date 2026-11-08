# 第165条：2811745d7b8d

项目 `sympy/sympy`；函数 `def regular_point(self)`。

历史基线 `9104980668755d0611af1de37d06e8401a0e2f98` + 原任务补丁。

状态 `confirmed_api_issue`；完整误用数量 `1`；克隆数量 `0`。

ImplicitRegion 没有多项式的 as_expr，应使用该项目类型的 equation。只修接收者接口后2维属性异常消失，仍有维数/搜索算法错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|9|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/runs/1792820298080243033_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/runs/1792820320639732672_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

在 ImplicitRegion 上使用它没有的 as_expr。

API：`ImplicitRegion.equation`。

implicit_region_expression 消除 as_expr AttributeError，仍因强制 x,y 解包而不能处理1维输入。

[历史 API 定义与可用性](contract_evidence.json)。

- 第7行：`poly = self.as_expr()`

## 其他错误

- 只实现二维搜索，没有一维/三维情况与正规点条件，搜索范围/实数性也不同。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[implicit_region_expression](implicit_region_expression.py)|1|3|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/runs/1792821827201761239_implicit_region_expression/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
