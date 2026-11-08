# evalution_pyja

HumanEvo Java/Python 评测工作区的剩余部分：评测脚本、数据集和历史运行输出。

## 内容

- `*.py`、`*.sh`：评测入口、上下文管理、批量 minimax 评测脚本。
- `HumanEvo/`：Java/Python 评测数据集（JSON）。
- `llm_results/`：LLM 结果处理脚本与数据。
- `*.out`、`*.log`：历史批量运行输出。
- `*.bak`：资源限制修改前的脚本和 README 备份。

## 未包含

- `testbed_java/`、`testbed_java_gold/`：Java 评测用仓库工作副本（约 19G），可由 `github.com:Galaxy428/*` 的 fork 重新 clone 并构建。
- `api_audit/`：Python API 审计项目，已单独上传到仓库根目录的 `api_audit/`。
- Python 虚拟环境、运行时缓存、`__pycache__/` 和 `.claude/`。

脚本中的绝对路径基于原机器 `/home/betterman/projects/evaluation_gxy/evaluation/`，复用时需要调整。
