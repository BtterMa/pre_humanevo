# 第 88 条：68519a9eca55

项目 `sympy/sympy`；函数 `def submodule_from_gens(self, gens, hnf=True, hnf_modulus=None)`。

历史基线 `73d32dac3ebbdd2af04e5eff71f4bb55b7477db7`；应用 task.json 内 test_patch、patch 后运行。

状态：`partially_attributed`；API 误用计数 `None`，克隆计数 `None`。

生成器坐标接口猜测错误阻止执行；排除后可确定 hermite_normal_form 收到了错误类型。继续修复仍有子模块构造、分母与空输入问题，数量未穷尽。

计数 null 表示完整数量未知；下限只统计 confirmed 项。

## 执行对照

|阶段|退出码|目标调用次数|日志|
|---|---:|---:|---|
|gold|0|196|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/batch_gold.log)|
|generated|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/batch_generated.log)|

## 问题及因果证据

### 1. api_misuse / confirmed

向要求 DomainMatrix 的 HNF 接口传 MutableDenseMatrix。

API：`sympy.polys.matrices.normalforms.hermite_normal_form`。

generator_coordinates_only：AttributeError MutableDenseMatrix.domain；coordinates_and_hnf_type 转为后续构造错误。

[API 历史定义及 base/patch 可用性](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/contract_evidence.json)；[生成代码](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/generated.py)。

- 第 58 行：`H = hermite_normal_form(M, D=hnf_modulus) if hnf_modulus is not None else hermite_normal_form(M)`

## 其他错误

- 坐标访问、submodule 不存在、分母缩放与矩阵切片尚未完整隔离。

## 局部实验

|修改版本|退出码|目标调用次数|日志|
|---|---:|---:|---|
|[generator_coordinates_only](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/generator_coordinates_only.py)|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/runs/1792809551804031224_generator_coordinates_only/test.log)|
|[coordinates_and_hnf_type](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/coordinates_and_hnf_type.py)|1|15|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/68519a9eca55/runs/1792809551726794396_coordinates_and_hnf_type/test.log)|

中间步骤失败不等于实验无效；需核对错误是否从被隔离调用转移到后续独立错误。所有失败标识及准确命令见 annotation.json。

## 局限

- 仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。
- Not a completed exhaustive API defect count.

[详细机器标注](annotation.json)；[任务数据](task.json)；[替换差异](gold_vs_generated.diff)。
