# 第104条：9bdb2af67992

项目 `marshmallow-code/marshmallow`；函数 `def from_dict(cls, fields: typing.Dict[str, ma_fields.Field], *, name: str = "GeneratedSchema") -> typing.Type["Schema"]`。

历史基线 `51238065d87d788532e50894ea52dafee1c97753` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

已消除评测替换重复 @classmethod 的问题并重跑。真正剩余失败是生成 Schema 默认加入全局注册表，未设置 Meta.register=False。类型构造调用有效，属于 from_dict 的配置/行为遗漏。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/runs/1792820974671555013_gold/test.log)|
|generated|1|6|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/runs/1792820975800197817_generated/test.log)|

## 其他错误

- 已消除评测替换重复 @classmethod 的问题并重跑。真正剩余失败是生成 Schema 默认加入全局注册表，未设置 Meta.register=False。类型构造调用有效，属于 from_dict 的配置/行为遗漏。

## 局限

- Generated and historical @classmethod are identical. Preserve exactly the historical decorator once; raw generated.py is unchanged.

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
