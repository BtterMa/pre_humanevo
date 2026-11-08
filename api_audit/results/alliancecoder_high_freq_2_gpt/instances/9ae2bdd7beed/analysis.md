# 第130条：9ae2bdd7beed

项目 `sympy/sympy`；函数 `def do_convert(self, expr, indices)`。

历史基线 `3e8695add7a25c8d70aeba7d6137496df02863fd` + 原任务补丁。

状态 `partially_attributed`；完整误用数量 `null`；克隆数量 `null`。

连续调用该转换类不存在的 free-index、tensor-element 和乘积索引 helper。局部推进证实接口族不属于历史类，转换算法仍未实现。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|20|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/runs/1792820201698246049_gold/test.log)|
|generated|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/runs/1792820200919166703_generated/test.log)|

## 问题与因果证据

### 1. api_misuse / confirmed

假定存在一组未定义的实例转换 helper。

API：`_ConvertArrayToIndexed / _get_array_element_or_slice`。

array_free_indices_placeholder 暴露下一 _get_tensor_element；array_leaf_api 使用现有叶节点 API 后转为 _get_indices_Mul。同组接口假设按一个已确认根因下限记录，不机械把每个名字重复计数。

[历史 API 定义与可用性](contract_evidence.json)。

- 第10行：`newargs = [self.do_convert(arg, inds) for arg, inds in zip(expr.args, self._get_indices_Mul(indices, expr))]`
- 第39行：`rec = self._get_free_indices_rec(expr)`
- 第44行：`return self._get_tensor_element(expr, indices)`

## 其他错误

- TensorProduct/Contraction 等算法方向错误，返回对象类型尚未全部隔离。

## 局部实验

|版本|退出码|调用数|日志|
|---|---:|---:|---|
|[array_free_indices_placeholder](array_free_indices_placeholder.py)（含诊断）|1|1|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/runs/1792821208508440046_array_free_indices_placeholder/test.log)|
|[array_leaf_api](array_leaf_api.py)|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/runs/1792821210565804322_array_leaf_api/test.log)|

失败的中间阶段用于隔离独立根因，不代表整体修复。诊断检查只揭示真实活动调用栈，不删除断言、不放宽异常捕获以制造通过。

## 局限

- 主计数 null 代表完整数量未知；confirmed 下限不能替代完整数量。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
