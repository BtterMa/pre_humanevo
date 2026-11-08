# 文件位置说明

目录已按用途整理，原有文件均保留。

|位置|内容|
|---|---|
|`inputs/`|两份模型生成 JSONL，以及任务要求 `dudit_task.md`|
|`results/retrieval_gpt/`|上一轮 retrieval GPT 审计的总报告、统计表和进度|
|`results/alliancecoder_high_freq_2_gpt/`|本轮 AllianceCoder 审计的独立报告、统计表和逐函数证据|
|`results/retrieval_gpt/instances/`|200 个以 instance_id 命名的逐函数证据目录|
|`scripts/`|审计、测试、局部实验和汇总脚本|
|`logs/`|过程日志、目录迁移记录及迁移前元数据备份|
|`docs/`|此前的说明文档、第一例说明和论文文本摘录|
|`.runtime/`|历史源码压缩包缓存、临时数据库文件和文档读取依赖（未纳入仓库）|
|`.venv*`、`.env36`|审计使用的隐藏 Python 环境（未纳入仓库，说明见 [环境说明](环境说明.md)）|

## 平时看哪里

- [总体审计报告](results/retrieval_gpt/report.md)
- [每函数统计表](results/retrieval_gpt/summary.csv)
- [进度与待确认记录](results/retrieval_gpt/progress.json)
- 具体问题：进入 `results/retrieval_gpt/instances/<instance_id>/`，先看 `analysis.md`。
- [任务要求](inputs/dudit_task.md)

retrieval GPT 结果对应 `inputs/retrieval_results_python_gpt(1).jsonl`；[AllianceCoder 本轮报告](results/alliancecoder_high_freq_2_gpt/report.md)对应 `inputs/results_alliancecoder_high_freq_2_no_label_gpt_completion(1).jsonl`。两轮标签与测试证据独立保存。

如需重跑，从本目录执行，例如 `python3 scripts/batch_audit.py evaluate --start 3 --end 3 --force`。历史日志中的命令保留执行时的原路径；元数据中的 `relocated_command`、`relocated_cwd` 和 `logs/reorganization.json` 可用于查找移动后的路径。
