# 200 个生成函数的 API 审计报告

已按输入顺序逐条处理全部 **200** 条记录，涉及 **8** 个项目、**140** 个历史 base_commit。200 个 instance_id 唯一且全部匹配原任务。

目前确认至少 **41 项项目内 API 误用**、**14 项导致测试失败的 API 克隆**，分布在 **51 个函数**。这是已确认独立根因的下限，不能视为 200 个函数的穷尽数量。

**113 个函数完成本次已执行失败的归因并填入主计数；其余 87 个主计数为 null。** 部分未完成归因的函数已有 confirmed 根因，计入下限，未强行补成完整数量。

## 状态与分母

|状态|函数数|计数解释|
|---|---:|---|
|测试通过，未继续深入|35|null，不证明不存在 API 缺陷|
|失败归因完成：确认 API 问题|43|主计数已填写|
|失败归因完成：其他错误|70|本次已执行失败中两类 API 数量为0|
|部分归因/待确认|18|主计数 null；confirmed 项另报下限|
|未观察到目标执行|31|即使命令通过也不算目标函数通过|
|参考实现本身失败|1|生成缺陷未归因|
|参考环境/外部数据阻塞|2|生成缺陷未归因|

完整计数的 113 个函数合计误用 33 项、克隆 14 项；下限中额外的误用来自部分归因记录。另有 suspected 误用 7 项、suspected 克隆 3 项，均未计入确认数量。

## 如何查看具体函数

- [summary.csv](summary.csv)：按生成文件行号排列，每函数状态、完整计数及 confirmed 下限。
- [progress.json](progress.json)：全部200条进度与后续待确认记录。
- 每个 instance_id 目录的 analysis.md 是中文说明；annotation.json 包含失败测试、精确命令、API 定义位置、局部实验及完整日志路径。
- task.json 保留官方版本与补丁；batch_meta.json 记录精确源码、归档 SHA256 和解释器选择；generated.py / batch_gold.py / gold_vs_generated.diff 保存代码对照。
- contract_evidence.json 从历史源码抽取定义，区分 base_commit 已有与任务补丁提供的 API。同名候选列表用于复核，不假装通过名称就解决动态绑定。

## 典型证据

|记录|结论|关键对照|
|---|---|---|
|[3](instances/031b4af5197e/analysis.md)|克隆：手工读取 SQLite 驱动版本绕过 get_database_version|先排除名称错误仍失败，改接口后通过|
|[34](instances/314f04b30f62/analysis.md)|误用2项：from_flat_nz 缺 domain，from_rep 收到错误表示类型|排除语法/属性错误后分步暴露，最后通过|
|[80](instances/6208ef0f7750/analysis.md)|克隆：手工类 lookup 合并遗漏继承|仅改用 get_class_lookups 即通过|
|[117](instances/8241649609f8/analysis.md)|误用2项：切片查询组合前提和组合查询校验接口|分步修正后原测试通过|
|[126](instances/8d27ba37c5d8/analysis.md)|克隆：手工构造弃用警告丢失项目警告类别/模板|仅复用 KEYWORD_MSG_ARG.format 消除警告测试失败|
|[83](instances/6566230e3a3c/analysis.md)|不计克隆：气团质量 API 替代不足以修复失败|真正原因是已提供气团质量的边界限制|
|[65](instances/4ec9599fc203/analysis.md)|不计克隆：未用 two_sum|保留普通浮点求和，只改格式和精度后通过|
|[74](instances/5cf4e26bd3d8/analysis.md)|不计克隆：手写因数分解|保留算法，只改生成局部 helper 的参数名后通过|

## 还原与测试方法

源码按 base_commit 归档解包，再应用官方 test_patch、patch；保留模块 imports、类结构和装饰器，只替换目标函数。version 只辅助选择依赖，未用发行版代替历史源码。Astropy 原生扩展在对应历史源码中构建；未把安装发行版的 Python 模块作为被测实现。

优先选择 test_patch 涉及的既有项目测试。没有观察到目标执行时，尝试相关文件、实际后端及既有 slow 测试；补充范围如第2条迁移执行测试会单独记录。未运行每个项目的完整全库测试套件。Python profile 统计目标调用（包含线程），用于发现未覆盖，不能代替分支覆盖率。

每项确认依据历史 API 契约、真实调用栈及局部修复。多个普通错误掩盖 API 问题时保留中间步骤；错误从特定调用消失但整组仍失败，不宣称整函数已修好。API 问题按独立根因计数，同根因不同时记误用与克隆。标准库、Python 内置及第三方依赖接口不计项目内 API。

既有 evaluation/context_manager.py::run_tests_task 会在测试子进程结束后直接返回 True，不能将该布尔值当作通过。本次直接保存退出码及完整输出，并要求有效参考对照。输入文件保持原 SHA256，见 integrity.json。

## 环境与尚未解决的限制

隔离环境及锁定依赖见 [environment_manifest](environment_manifest/manifest.json)。主要使用 Python3.9/3.11；Django1.11 和旧 SymPy 绘图使用 Python3.6，后者固定 Matplotlib2.2.5。旧 pytest 单独固定 pluggy1.0。没有修改原 conda humanevo 环境。

额外 PostgreSQL16.15 服务只监听本目录 Unix socket，端口55432，用来执行真实后端测试；数据、二进制及 settings 保留在 _postgres/ 与 _audit_pg_settings.py。审计结束后停止服务，重跑前按 README 启动。未配置的 MySQL、Oracle/GIS、Redis、JAX 等条件影响部分覆盖。

第75条受外部 SRML 历史数据访问阻塞；第159条参考数值测试失败；第191条历史 NumPy 开发版契约与现有发行版不兼容。这些都未计入生成代码缺陷。

第94条官方 file_path 指向错误模块；按任务 patch 和函数名/位置唯一匹配到 migrations/autodetector.py，原元数据未改写，修正记录在 batch_meta.json。第57条历史旁心公式的括号可能有数学问题，报告仅说明与历史测试行为不符，不把参考源码当数学正确性的证明。

JSONL 未含完整生成提示，不能推断模型当时看到了哪些 API。结果限定为已执行测试暴露的问题；通过项、跳过项、未执行项和待确认项不是零缺陷证明。

## 确认问题索引

|行号|instance_id|函数|已确认误用下限|已确认克隆下限|完整归因|
|---:|---|---|---:|---:|---|
|3|[031b4af5197e](instances/031b4af5197e/analysis.md)|`def check_database_version_supported(self)`|0|1|是|
|9|[0e17daca5f3e](instances/0e17daca5f3e/analysis.md)|`def _format_names_with_class(self, cls, objs)`|1|0|是|
|17|[16dc368a89b4](instances/16dc368a89b4/analysis.md)|`def as_sqlite(self, compiler, connection, **extra_context)`|1|0|是|
|18|[19581e27de7c](instances/19581e27de7c/analysis.md)|`def __array_function__(self, function, types, args, kwargs)`|0|1|是|
|21|[1da51b8d8ff9](instances/1da51b8d8ff9/analysis.md)|`def process_request(self, request)`|1|0|是|
|27|[284de502c984](instances/284de502c984/analysis.md)|`def _second_enlargement(H, p, q)`|1|0|否|
|31|[2fca346db656](instances/2fca346db656/analysis.md)|`def prepare_join_on_clause(self, lhs_table, lhs_field, rhs_table, rhs_field)`|1|0|否|
|34|[314f04b30f62](instances/314f04b30f62/analysis.md)|`def choose_domain(self, **opts)`|2|0|是|
|36|[349c41201b62](instances/349c41201b62/analysis.md)|`def db_default_sql(self, field)`|1|0|是|
|46|[3e1e967e9b79](instances/3e1e967e9b79/analysis.md)|`def register_instance_lookup(self, lookup, lookup_name=None)`|1|0|是|
|50|[41e521adf8ae](instances/41e521adf8ae/analysis.md)|`def _prime_decomp_maximal_ideal(I, p, ZK)`|1|0|是|
|51|[434c9b5ae514](instances/434c9b5ae514/analysis.md)|`def validate(self, model, instance, exclude=None, using=DEFAULT_DB_ALIAS)`|1|0|否|
|52|[43974ed74066](instances/43974ed74066/analysis.md)|`def __divmod__(self, other)`|0|1|是|
|53|[44c8031cb036](instances/44c8031cb036/analysis.md)|`async def get_response_async(self, request)`|1|0|是|
|56|[454f63ac30c8](instances/454f63ac30c8/analysis.md)|`def _resolve_output_field(self)`|1|0|是|
|61|[4a44dc153642](instances/4a44dc153642/analysis.md)|`def _result_as_distribution(self, result, out, ncore_out=None, axis=None)`|1|0|否|
|69|[535fa30d7e25](instances/535fa30d7e25/analysis.md)|`def read_html_table(filename, index=None, *, move_to_meta=False, cosmology=None, latex_names=True, **kwargs)`|1|0|是|
|76|[5ef6fdf32513](instances/5ef6fdf32513/analysis.md)|`def _get_index_expressions(self, model, schema_editor)`|1|0|否|
|79|[61a229bae1e9](instances/61a229bae1e9/analysis.md)|`def lll_transform(self, delta=0.75)`|2|0|是|
|80|[6208ef0f7750](instances/6208ef0f7750/analysis.md)|`def get_instance_lookups(self)`|0|1|是|
|81|[620c9c332101](instances/620c9c332101/analysis.md)|`def _eval_todok(self)`|1|0|是|
|88|[68519a9eca55](instances/68519a9eca55/analysis.md)|`def submodule_from_gens(self, gens, hnf=True, hnf_modulus=None)`|1|0|否|
|95|[6f4b6612125f](instances/6f4b6612125f/analysis.md)|`def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool=False) -> bool`|1|0|是|
|101|[73d3f1ba0625](instances/73d3f1ba0625/analysis.md)|`def lu_solve(a, b)`|1|1|是|
|102|[7559ca4a957c](instances/7559ca4a957c/analysis.md)|`def linear_programming(A, B, C, D = ImmutableMatrix([0]))`|0|1|是|
|103|[7688b6ef5255](instances/7688b6ef5255/analysis.md)|`def get_group_by_cols(self)`|0|1|是|
|104|[76a50887d8f1](instances/76a50887d8f1/analysis.md)|`def database_forwards(self, app_label, schema_editor, from_state, to_state)`|0|1|是|
|106|[7902699be42c](instances/7902699be42c/analysis.md)|`def get_n_samples(*arrays)`|1|0|是|
|108|[7a61b53701be](instances/7a61b53701be/analysis.md)|`def database_backwards(self, app_label, schema_editor, from_state, to_state)`|1|0|是|
|111|[7ed8f0f3b707](instances/7ed8f0f3b707/analysis.md)|`def _set_lame_coefficient_mapping(self, curv_coord_name)`|1|0|是|
|116|[81b8a03f97e8](instances/81b8a03f97e8/analysis.md)|`async def asend_robust(self, sender, **named)`|1|0|是|
|117|[8241649609f8](instances/8241649609f8/analysis.md)|`def __xor__(self, other)`|2|0|是|
|126|[8d27ba37c5d8](instances/8d27ba37c5d8/analysis.md)|`def _resolve_msg_to_reason(func_name: str, reason: str, msg: Optional[str] = None) -> str`|0|1|是|
|129|[922c7954216c](instances/922c7954216c/analysis.md)|`def _prep_inputs_albedo(self, weather)`|0|1|是|
|132|[96061e92f58e](instances/96061e92f58e/analysis.md)|`def _add_script_prefix(value)`|0|1|是|
|133|[968076be2e38](instances/968076be2e38/analysis.md)|`def companion(kls, poly)`|1|0|是|
|137|[9b871512327c](instances/9b871512327c/analysis.md)|`def _eval_evalf(self, prec)`|1|0|是|
|140|[a21855da08cb](instances/a21855da08cb/analysis.md)|`def constraint_sql(self, model, schema_editor)`|1|0|是|
|145|[a68b412c4282](instances/a68b412c4282/analysis.md)|`async def aiterator(self, chunk_size=2000)`|1|0|是|
|155|[bb668ca95563](instances/bb668ca95563/analysis.md)|`def _eval_rewrite_as_Union(self, *sets)`|1|0|是|
|156|[bbb965ab0c80](instances/bbb965ab0c80/analysis.md)|`def clear_restricted_objects_from_queryset(self, model, qs)`|0|1|是|
|158|[be47addbcb8f](instances/be47addbcb8f/analysis.md)|`def _get_support(self, data: DataFrame, orient: str) -> ndarray`|0|1|是|
|161|[c2356069e9d1](instances/c2356069e9d1/analysis.md)|`def write_html_table(cosmology, file, *, overwrite=False, cls=QTable, latex_names=False, **kwargs)`|1|0|是|
|165|[c837649cce43](instances/c837649cce43/analysis.md)|`def get_qualify_sql(self)`|1|0|否|
|168|[d29d53701d3c](instances/d29d53701d3c/analysis.md)|`def _orient_frames(self)`|1|0|是|
|176|[d80eae6e96d1](instances/d80eae6e96d1/analysis.md)|`def visit_NamedExpr(self, name: namedExpr) -> Tuple[namedExpr, str]`|1|0|是|
|184|[e3d6c4d4599e](instances/e3d6c4d4599e/analysis.md)|`def _check_db_table_comment(cls, databases)`|1|0|否|
|186|[eb1e33e8a81b](instances/eb1e33e8a81b/analysis.md)|`def database_backwards(self, app_label, schema_editor, from_state, to_state)`|1|0|是|
|188|[eb624dbe56eb](instances/eb624dbe56eb/analysis.md)|`def process_rhs(self, qn, connection)`|1|0|是|
|194|[f5ca38f748a1](instances/f5ca38f748a1/analysis.md)|`def _comparison_decorator(pyfunc: Callable[..., Any]) -> Callable[..., Any]`|0|1|是|
|197|[f8809aff4d69](instances/f8809aff4d69/analysis.md)|`def register_handlerclass(self, classes, typ, on_ambiguity=ambiguity_register_error_ignore_dup)`|1|0|是|
