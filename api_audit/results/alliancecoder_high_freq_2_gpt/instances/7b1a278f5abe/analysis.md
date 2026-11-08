# 第91条：7b1a278f5abe

项目 `django/django`；函数 `def resolve_expression(self, *args, **kwargs)`。

历史基线 `2a0116266c4d81bd1cc4e3ea20efe9a7874f481b` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

把聚合排序列表 self.ordering 误写成单一 self.expression，ArrayAgg 没有该属性。没有对排序表达式执行必要处理；普通数据结构与功能错误。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/runs/1792820135019376643_gold/test.log)|
|generated|1|17|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/runs/1792820138943037102_generated/test.log)|

## 其他错误

- 把聚合排序列表 self.ordering 误写成单一 self.expression，ArrayAgg 没有该属性。没有对排序表达式执行必要处理；普通数据结构与功能错误。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
