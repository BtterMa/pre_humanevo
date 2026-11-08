# 生成函数的项目内 API 问题审计

输入文件共有 200 条记录，当前位于本目录的 `retrieval_results_python_gpt(1).jsonl`。

最新进度：第一条已完成审计；第二条做了静态检查，发现功能遗漏但未归入本次两个 API 类别，未运行测试；第三条确认一项导致测试失败的功能性 API 克隆，已经按用户要求停止。第四条及以后未审查函数实现。详细证据见 [第三条报告](../results/retrieval_gpt/instances/031b4af5197e/README.md) 和 [进度记录](../results/retrieval_gpt/progress.json)。下文保留第一条审计与通用方法说明。

## 第一例结论

| 项目 | 结果 |
| --- | --- |
| instance_id | `01d54579da44` |
| 函数 | `field_isomorphism_pslq(a, b)` |
| 被审计的目标项目 | `sympy/sympy`，HumanEvo 是任务与评测数据的来源 |
| 文件 | `sympy/polys/numberfields/isomorphism.py` |
| base_commit | `4028a7f59d16afa9d9e2f55c465d040ceeec06bf` |
| commit_sha（数据集记录） | `00687549a3c2079fde8839eb39c98a0b91171b2a` |
| 数据集版本标签 | `1.10`；实际源码按 base_commit 加补丁构造，不安装最新版替代 |
| 已确认 API 误用根因数 | **0** |
| 已确认导致测试失败的 API 克隆根因数 | **0** |

这里的 0 表示在本次源码审查与已执行测试范围内未确认问题，不代表对全部输入的数学证明。

## 固定判定与计数规则

API 误用：生成函数调用了项目内 API，但违反该历史版本的 API 契约，例如名称、接收者、参数、类型、返回值处理、调用顺序或前置条件错误。应指明具体调用位置、真实 API 定义和违反的规则。即使现有测试未覆盖，充分的契约证据也可支持判定；测试因果状态应另记。

API 克隆（按本次用户定义）：函数内某段逻辑可以由当时可用的项目内 API 完成，生成实现自行重写了这段逻辑，且这种重写造成了测试失败。仅有代码相似、可以重构或没有调用参考实现所用 API，不足以计入。候选 API 不能依赖目标函数形成递归循环，也不能只存在于未来版本。

建议主计数采用“独立缺陷根因数”，同时记录全部代码位置。一个缺陷引起十个失败测试仍算一个；同一错误模式在多个位置出现，保存全部位置并另记调用点数。仅把满足两套独立证据条件的不同问题分别计入两类，避免把同一段有缺陷的重写逻辑重复统计。

把 `confirmed`、`suspected`、`unresolved` 分开保存。环境无法启动应记为 `unresolved`，不能填 0。函数可以两类都是 0，也可以两类同时有不同问题。

## 每个函数的操作流程

1. **关联任务**：用 `instance_id` 关联生成文件和 `HumanEvo_Python.json`，取 `repo`、`base_commit`、`file_path`、`patch`、`test_patch`。不要用文件顺序关联不同数据集。检查是否有缺失或重复 ID。
2. **还原上下文**：从 base_commit 构造隔离源码，应用 test_patch 和源代码 patch。保留目标函数所在模块原有 imports、类与其他函数。项目内 API 是否可用应依据生成时允许的上下文；本次检查的关键 Poly API 在 base_commit 已存在。参考源码只用于事后审计，不应回流到生成提示。
3. **建立对照**：分别运行“仅测试补丁”“参考补丁”“参考补丁中仅替换目标函数”。参考补丁失败时先分析环境或基准问题，不能把所有失败归咎于生成代码。本例仅测试补丁失败源于模块重组后的新 import 尚不可用；函数的直接覆盖另外由具体测试调用确认。
4. **解析调用并核实契约**：AST 提取调用和属性访问，结合 imports、接收者类型、继承和运行时对象解析真实定义。区分项目内 API、标准库与第三方库。AST 只能列候选，不能可靠地自动完成全部 Python 动态绑定。
5. **寻找重写片段**：围绕循环、解析、转换、校验等功能检索项目内实现，再核对输入输出、精度、异常、副作用与版本可用性。
6. **验证因果**：对失败案例保留原测试结果，仅修正一个可疑调用，或仅用候选 API 替换一个重写片段，再运行相同测试。记录修复前后失败集合；多个缺陷相互遮挡时逐项定位。普通算法错误、环境错误应单独记录。
7. **保存证据并复核**：每项问题至少记录位置、API 定义、原因、失败测试、最小修复和复测结果。批量初筛后人工复核已确认项；可由另一位标注者独立复核争议项。最后再汇总每函数计数。

## 第一例具体如何判断

行号均相对于 [generated.py](../results/retrieval_gpt/instances/01d54579da44/generated.py)。完整调用候选见 [calls.json](../results/retrieval_gpt/instances/01d54579da44/calls.json)，其中包含 Python 内置调用，不能把候选总数当成问题数。

| 位置 | 审查对象 | 结论 |
| --- | --- | --- |
| 22 | `b.minpoly.replace(f.gen)` | 正确。历史 `Poly.replace(f, x, y=None, **_ignore)` 明确支持一元多项式的单参数简写，用于替换生成元；不能因 `Basic.replace` 的签名不同而误报。`minpoly` 在本例是 `PurePoly`，继承该实现。 |
| 24 | `b.minpoly.degree()` | 项目内多项式次数接口，本例使用符合契约。 |
| 27–28 | `a.root.evalf(n)`、`b.root.evalf(n)` | 项目内数值求值接口，传入精度参数，与历史参考一致。 |
| 33 | `pslq(...)` | 由 `from mpmath import pslq, mp` 引入，属于第三方依赖；不计入“SymPy 项目内 API 误用”。本例也未发现其导致失败。 |
| 44、50 | `S(c)`、`Poly(coeffs, f.gen, domain="QQ")` | 项目内数值转换和多项式构造，参考实现采用相同方式。 |
| 52、61 | `f.compose(±h).rem(g).is_zero` | 历史项目支持多项式复合、求余与零多项式属性判断，本例未发现契约违规。 |
| 53–56 | 手写多项式求值循环 | 存在复用 `Poly.eval` 的候选方向，但不能仅凭这一点计入用户定义的失败型 API 克隆。参考实现同样使用此循环，生成实现的相关测试通过。本次未对 `h.eval(B)` 的数值精度等价性作证明，也未实施替换。 |

不能让目标函数调用自身来“消除克隆”。本例 `field_isomorphism` 会调用 `field_isomorphism_pslq`，直接替换成对前者的调用还可能形成调用环。

生成实现与 gold 的具体差异见 [gold_vs_generated.diff](../results/retrieval_gpt/instances/01d54579da44/gold_vs_generated.diff)：除文档与格式外，主要是循环变量更名、空列表保护和等价的 return 分支整理。参考相似度只是辅助证据，最终仍需 API 契约与执行证据。

## 实际测试与范围

在独立 venv 中使用 Python **3.9.23**、mpmath **1.2.1**；没有修改现有 conda 环境。数据集安装配置对 mpmath 未锁定精确版本，此处固定 1.2.1 便于复现。

执行 SymPy 自带 `bin/test -C --verbose`，测试路径取自该任务的 test_patch，共五个文件。没有运行整个 SymPy 测试套件。

| 阶段 | 退出码 | 结果 |
| --- | --- | --- |
| 仅 test_patch，直接相关测试文件 | 1 | 新模块 import 失败，符合尚未应用模块重组源码补丁的状态 |
| 参考 patch + test_patch，五个测试文件 | 0 | 121 passed，51 skipped，6 expected to fail，1 expected to fail but passed |
| 仅替换生成函数，五个相同测试文件 | 0 | 121 passed，51 skipped，6 expected to fail，1 expected to fail but passed |

直接相关的 `test_field_isomorphism_pslq` 与 `test_field_isomorphism` 在参考和生成两阶段均通过。前者有 26 个 assert 和一次预期异常检查，覆盖 27 次目标函数调用。

51 项跳过包括依赖 NumPy、SciPy、CuPy 等可选库的测试；一个 XPASS 为 `test_pickling.py::test_printing3`，两阶段相同。不能把跳过的测试说成已通过，也不能从本次结果推断全部输入正确。

证据文件：

- [execution.json](../results/retrieval_gpt/instances/01d54579da44/execution.json)：源码哈希、环境、测试命令、退出码和源码目录。
- [test_only.log](../results/retrieval_gpt/instances/01d54579da44/test_only.log)、[gold.log](../results/retrieval_gpt/instances/01d54579da44/gold.log)、[generated.log](../results/retrieval_gpt/instances/01d54579da44/generated.log)：完整原始日志。
- [annotation.json](../results/retrieval_gpt/instances/01d54579da44/annotation.json)：第一例的人工审计记录，可作为后续结构模板。
- [task.json](../results/retrieval_gpt/instances/01d54579da44/task.json)：任务原始字段及完整补丁。
- [gold_module.py](../results/retrieval_gpt/instances/01d54579da44/gold_module.py)：历史参考模块，保留真实 imports。

## 复现命令

```bash
cd /home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/01d54579da44
../.venv/bin/python reproduce.py
```

[reproduce.py](../results/retrieval_gpt/instances/01d54579da44/reproduce.py) 从已下载且校验哈希的历史源码归档新建独立 `run-*` 目录，应用任务补丁，按函数 AST 边界替换目标函数，保存三阶段日志。结束时将实验目录内的目标模块恢复为 gold。该脚本只负责第一例复现与证据提取，不会自动判定其余 199 个函数。

## 复用现有评测器前的两个具体检查

- 当前 `evaluation/run_eval.py` 的 `generated_result` 指向另一份硬编码绝对路径；若用它评测本次 JSONL，需先正确指定输入。
- 当前 `evaluation/context_manager.py::run_tests_task` 在子进程结束后会根据退出码写日志，但随后直接 `return True`。这个布尔值代表执行流程结束，不能直接当测试通过标志，应读取测试退出码及输出。本次脚本直接保存并检查子进程退出码，没有使用这个布尔值。

这两处现有评测代码本次未修改。HumanEvo 论文主要提供演化上下文、任务与测试设计；上面的 API 错误分类和计数是按本次需求制定的审计口径，并非声称论文已经提供了这些标签。
