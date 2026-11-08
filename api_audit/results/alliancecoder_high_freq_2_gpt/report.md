# AllianceCoder 200 个生成函数 API 审计

已逐条处理全部 **200** 条，200个唯一 instance_id 均匹配 HumanEvo Python 原任务，涉及 **8** 个项目和 **140** 个历史基线。输入顺序与上一轮不同，始终按 ID 关联。

确认至少 **54 项 API 误用、11 项 API 克隆**，涉及 **53 个函数**。这是已确认独立根因的下限；包含部分归因记录中已充分验证的项目，不是200个函数的穷尽数量。

**104 个函数完成本轮已执行失败的归因；其余 96 个完整计数为 null。** API 克隆采用任务给定的功能性定义，不是文本相似度克隆；缺少某次 API 调用本身不够计数。

|处理状态|函数数|含义|
|---|---:|---|
|测试通过未深入|42|目标确有执行；计数null，不证明无潜在错误|
|已完成归因：API问题|41|完整主计数已填写|
|已完成归因：其他错误|63|本轮已执行失败中两类主计数0|
|部分归因/待确认|20|主计数null，confirmed另报下限|
|目标未覆盖|31|命令通过不等于目标测试通过|
|参考环境/外部数据阻塞|2|不归因于生成代码|
|参考测试失败|1|不归因于生成代码|

另有 suspected 误用 5 项、suspected 克隆 3 项，未计入确认数。统计分母为全部200条；null 不按0处理。

## 结果与证据

- [summary.csv](summary.csv)：逐函数状态、完整计数及确认下限。
- [progress.json](progress.json)：全部记录与后续待确认行号。
- instances/<instance_id>/analysis.md：中文分析；annotation.json：准确命令、失败测试、API定义、局部修复及复测日志。
- task.json、generation_record.json、generated.py、batch_gold.py、gold_vs_generated.diff 分别保留任务、该条输入的检索/描述字段、生成/参考代码及差异。
- [integrity.json](integrity.json)：输入、源码归档哈希、生成文件和模块恢复检查。

## 测试及版本控制

复用上一轮经核验的 base_commit+test_patch+patch 历史树和 Astropy 编译产物，按任务一致性和参考模块字节校验后复制为独立源码。每条重新运行参考实现与新生成实现，不复制上一轮缺陷标签；没有用安装发行版替代历史 Python 源码。新旧输入没有完全相同的生成代码，执行环境与调用层级均重新核验。

优先运行任务补丁对应的真实项目测试，并沿用已核验的后端/既有 slow 测试范围。第2条补充 FLRW 的既有等价测试，第52条补充既有迁移执行测试以真正执行目标。旧绘图参考超时后扩大运行时间并重跑，建立有效对照后才归因。没有删测试、改断言或用扩大异常捕获制造通过。未运行所有项目的完整全库测试。

新输入第104条自带与原模块相同的 @classmethod；已修复替换脚本的重复装饰器问题并保存重跑前记录。原有装饰器只保留一次，raw generated.py 未修改。第73条原始语法错误仍照实保留，局部语法修复只用于继续识别被掩盖的 API 问题。

profile 事件按文件、函数名和 AST 范围匹配，只用于判断是否观察到目标执行；同名嵌套代码可能被包含，不能将该数当作精确调用次数或分支覆盖率。

API 接口来自该历史源码，区分 base 已有与任务补丁提供。同名定义仅为检索候选，结合实际接收者、调用栈和实验判断；不把模型输入的 retrieved_apis 描述自动当作当时可用的真实 API。标准库、Python内置及第三方调用均排除在项目API误用数之外。

每个根因只计一次，同一问题不重复计入误用/克隆。部分问题需要先排除名称、语法、输出协议或运动学错误；中间步骤全部保留。对同一调用处尚不能拆清的接口问题只报已确认下限，完整计数继续为null。

## 代表案例

|输入行|结论|关键对照|
|---:|---|---|
|[7](instances/7902699be42c/analysis.md)|误用：Distribution 属性接收者错误|只把 array.distribution.n_samples 改为 array.n_samples 后通过。|
|[20](instances/6f4b6612125f/analysis.md)|误用2项：等价与相等协议|修正递归分派后仍有严格相等失败，再修正协议后通过。|
|[37](instances/aea92132c4cb/analysis.md)|克隆：手工 DDL 漏模板字段|先补名称仍 KeyError condition，只换父类构造 API 后通过。|
|[108](instances/6affdae3b3c1/analysis.md)|不计克隆：手写 DNI|只修 tools.cosd 名称、保留手写计算即通过。|
|[112](instances/6566230e3a3c/analysis.md)|不计克隆：气团质量公式|保留手写公式，仅修>=90度边界即通过。|
|[169](instances/2397346b4582/analysis.md)|误用：公开ODE分派器与简化器|活动栈诊断证实重入；内部后端后再修 odesimp 实参，通过原测试。|
|[189](instances/093434a3ee9e/analysis.md)|误用与克隆独立存在|位置前提、速度参考系和 v2pt 刚体传输通过分步与互补控制隔离。|

## 局限与复现

参考环境阻塞为第5条 NumPy 开发版兼容、第116条 SRML 历史网络数据；第161条参考数值测试自身失败。这三条不报告生成缺陷。MySQL/Oracle/GIS/Redis/JAX 等后端或可选依赖尚未配置的部分记录仍未覆盖。

第181条旁心历史参考公式的括号可能有数学问题，仅报告与既有测试行为不一致，不把参考实现当唯一数学真值。API问题只覆盖已执行测试暴露的错误，未覆盖/通过/部分归因项均不能视作无缺陷。

本轮使用既有隔离 Python3.9/3.11/3.6 环境，依赖版本保存于 environment_manifest/。临时 PostgreSQL16.15 仅使用本机 Unix socket；完成后停止服务，源码、数据库数据和复现入口保留。

在 api_audit 根目录运行 `python3 scripts/alliance_audit.py evaluate --start 7 --end 7 --force` 可重跑第7条；局部版本见各实例 controls.json 和对应 .py。执行新测试不会自动改变逐项审查结论，重新汇总用 `python3 scripts/alliance_finish.py`。

## 已确认根因索引

|行号|实例与分析|误用下限|克隆下限|归因完成|
|---:|---|---:|---:|---|
|2|[6b86b273ff34](instances/6b86b273ff34/analysis.md)|1|0|否|
|7|[7902699be42c](instances/7902699be42c/analysis.md)|1|0|是|
|9|[19581e27de7c](instances/19581e27de7c/analysis.md)|0|1|是|
|10|[4a44dc153642](instances/4a44dc153642/analysis.md)|1|0|否|
|18|[9400f1b21cb5](instances/9400f1b21cb5/analysis.md)|1|0|是|
|19|[f5ca38f748a1](instances/f5ca38f748a1/analysis.md)|0|1|是|
|20|[6f4b6612125f](instances/6f4b6612125f/analysis.md)|2|0|是|
|30|[eb1e33e8a81b](instances/eb1e33e8a81b/analysis.md)|1|0|是|
|33|[86e501496586](instances/86e501496586/analysis.md)|1|0|是|
|36|[7a61b53701be](instances/7a61b53701be/analysis.md)|1|0|是|
|37|[aea92132c4cb](instances/aea92132c4cb/analysis.md)|0|1|是|
|47|[98010bd9270f](instances/98010bd9270f/analysis.md)|1|0|是|
|51|[2fca346db656](instances/2fca346db656/analysis.md)|2|0|否|
|54|[c837649cce43](instances/c837649cce43/analysis.md)|1|0|否|
|59|[da4ea2a5506f](instances/da4ea2a5506f/analysis.md)|1|0|否|
|61|[108c995b953c](instances/108c995b953c/analysis.md)|1|0|是|
|62|[3ada92f28b4c](instances/3ada92f28b4c/analysis.md)|2|0|是|
|70|[eb624dbe56eb](instances/eb624dbe56eb/analysis.md)|1|0|是|
|73|[a88a7902cb4e](instances/a88a7902cb4e/analysis.md)|1|0|是|
|74|[349c41201b62](instances/349c41201b62/analysis.md)|1|0|是|
|79|[bbb965ab0c80](instances/bbb965ab0c80/analysis.md)|0|1|是|
|80|[44c8031cb036](instances/44c8031cb036/analysis.md)|2|0|是|
|82|[434c9b5ae514](instances/434c9b5ae514/analysis.md)|1|0|否|
|87|[8241649609f8](instances/8241649609f8/analysis.md)|1|0|是|
|111|[922c7954216c](instances/922c7954216c/analysis.md)|0|1|是|
|119|[d80eae6e96d1](instances/d80eae6e96d1/analysis.md)|1|0|是|
|120|[8d27ba37c5d8](instances/8d27ba37c5d8/analysis.md)|1|1|是|
|123|[d4ee9f58e586](instances/d4ee9f58e586/analysis.md)|1|0|是|
|125|[be47addbcb8f](instances/be47addbcb8f/analysis.md)|1|0|是|
|130|[9ae2bdd7beed](instances/9ae2bdd7beed/analysis.md)|1|0|否|
|135|[210e3b160c35](instances/210e3b160c35/analysis.md)|1|0|是|
|139|[a512db2741cd](instances/a512db2741cd/analysis.md)|1|0|否|
|146|[73d3f1ba0625](instances/73d3f1ba0625/analysis.md)|1|1|是|
|150|[284de502c984](instances/284de502c984/analysis.md)|1|0|否|
|151|[68519a9eca55](instances/68519a9eca55/analysis.md)|1|0|是|
|152|[4a8596a7790b](instances/4a8596a7790b/analysis.md)|1|0|是|
|153|[41e521adf8ae](instances/41e521adf8ae/analysis.md)|1|0|是|
|154|[dac53c17c250](instances/dac53c17c250/analysis.md)|1|0|否|
|157|[01d54579da44](instances/01d54579da44/analysis.md)|1|0|否|
|163|[52f11620e397](instances/52f11620e397/analysis.md)|1|0|是|
|164|[61a229bae1e9](instances/61a229bae1e9/analysis.md)|2|0|是|
|165|[2811745d7b8d](instances/2811745d7b8d/analysis.md)|1|0|是|
|168|[7045d16ae7f0](instances/7045d16ae7f0/analysis.md)|1|0|否|
|169|[2397346b4582](instances/2397346b4582/analysis.md)|2|0|是|
|173|[7559ca4a957c](instances/7559ca4a957c/analysis.md)|0|1|是|
|179|[43974ed74066](instances/43974ed74066/analysis.md)|0|1|是|
|180|[c17edaae86e4](instances/c17edaae86e4/analysis.md)|0|1|是|
|183|[f8809aff4d69](instances/f8809aff4d69/analysis.md)|1|0|是|
|184|[5cf4e26bd3d8](instances/5cf4e26bd3d8/analysis.md)|1|0|是|
|188|[d29d53701d3c](instances/d29d53701d3c/analysis.md)|2|0|是|
|189|[093434a3ee9e](instances/093434a3ee9e/analysis.md)|2|1|是|
|197|[314f04b30f62](instances/314f04b30f62/analysis.md)|2|0|是|
|200|[9b871512327c](instances/9b871512327c/analysis.md)|1|0|是|
