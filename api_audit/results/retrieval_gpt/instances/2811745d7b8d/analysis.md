# 第 26 条：2811745d7b8d

项目 `sympy/sympy`；函数 `def regular_point(self)`。

历史基线 `9104980668755d0611af1de37d06e8401a0e2f98`；应用 task.json 内 test_patch、patch 后运行。

状态：`other_error_attributed`；API 误用计数 `0`，克隆计数 `0`。

点搜索算法只处理两个变量并改变搜索顺序，遗漏一维/三维情形；subs/equals 等项目接口的使用未发现契约违规。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|9|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2811745d7b8d/batch_gold.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2811745d7b8d/batch_generated.log)|

## 其他错误

- 点搜索算法只处理两个变量并改变搜索顺序，遗漏一维/三维情形；subs/equals 等项目接口的使用未发现契约违规。

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
