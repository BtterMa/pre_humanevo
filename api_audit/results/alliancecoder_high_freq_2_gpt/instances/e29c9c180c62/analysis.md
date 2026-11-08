# 第31条：e29c9c180c62

项目 `django/django`；函数 `def rename_index(self, app_label, model_name, old_index_name, new_index_name)`。

历史基线 `20e65a34aea0ace077033c84854dcf225e248f8c` + 原任务补丁。

状态 `other_error_attributed`；完整误用数量 `0`；克隆数量 `0`。

直接修改共享 Index.name，未克隆索引或 reload_model，迁移状态和已缓存模型不一致。没有手工实现复制/模型重载算法，仅遗漏相关动作，不把缺少 clone/reload_model 本身认定为 API 克隆。

## 执行对照

|阶段|退出码|目标调用数|日志|
|---|---:|---:|---|
|gold|0|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/e29c9c180c62/runs/1792819974928501093_gold/test.log)|
|generated|1|2|[日志](/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/e29c9c180c62/runs/1792819976053366844_generated/test.log)|

## 其他错误

- 直接修改共享 Index.name，未克隆索引或 reload_model，迁移状态和已缓存模型不一致。没有手工实现复制/模型重载算法，仅遗漏相关动作，不把缺少 clone/reload_model 本身认定为 API 克隆。

[标注与完整失败集合](annotation.json)；[任务](task.json)；[生成代码](generated.py)；[参考](batch_gold.py)；[差异](gold_vs_generated.diff)。
