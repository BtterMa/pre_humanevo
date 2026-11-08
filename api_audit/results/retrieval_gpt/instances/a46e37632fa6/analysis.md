# 第 141 条：a46e37632fa6

项目 `django/django`；函数 `def clear_restricted_objects_from_set(self, model, objs)`。

历史基线 `33eecfa7405ea997669f8edb61c596c3f295c793`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

将 model->field->set 的限制记录当成一层集合处理，错误修改字典结构；当前错误为容器布局理解错误，未确认项目方法调用误用。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|37|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a46e37632fa6/batch_gold.log)|
|generated|1|18|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a46e37632fa6/batch_generated.log)|

## 其他错误

- 将 model->field->set 的限制记录当成一层集合处理，错误修改字典结构；当前错误为容器布局理解错误，未确认项目方法调用误用。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
