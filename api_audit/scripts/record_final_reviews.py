"""Materialize explicit case-by-case findings; never infer labels from failure alone."""
import json
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks, write_json

tasks = load_tasks()
reviews = json.loads((ROOT/'manual_reviews.json').read_text())

def record(n, note, issues=(), other=(), complete=True, controls=()):
    ident = tasks[n-1][1]['instance_id']
    reviews[ident] = dict(
        review_status=('confirmed_api_issue' if issues else 'other_error_attributed') if complete else 'partially_attributed',
        attribution_complete=complete, note=note, issues=list(issues),
        other_errors=list(other), control_evidence=list(controls),
        limitations=[] if complete else ['仍有未隔离的错误或分类边界；主计数为 null，confirmed 项仅作为下限。'])

def issue(kind, api, root, evidence, status='confirmed'):
    return dict(category=kind, status=status, api=api, root_cause=root,
                code_location='generated.py', api_availability='base_commit 加任务 patch/test_patch 的历史源码；可用性逐项见 contract_evidence.json。',
                evidence=evidence, failed_tests_log='见 batch_execution.json 中 generated.log 的准确路径',
                local_fix_and_retest='controls.json')

ordinary = {
 11:'Schlick IAM 的归一化公式错误：额外引入 R0=0.04，数值断言不符。只有 NumPy 运算，没有已执行的项目 API 误调用。',
 16:'零空间基底的行列方向和非单位枢轴处理错误。A.new 的调用形态合法，但传入的数据来自错误算法；没有将数学结果不正确机械算成构造 API 误用。',
 20:'options 已带 classes，又显式给 nodes.literal(classes=...)，触发重复关键字 TypeError。nodes.literal 属于第三方 Docutils，本研究不计为 Sphinx 项目内 API 误用。',
 23:'没有实现 Lie 群 ODE 求解，最终抛出 NotImplementedError。未写求解流程属于功能遗漏；只因参考调用 _ode_lie_group 不足以认定克隆。',
 25:'doit 只重建 self.func 原函数，没有展开肌腱力长度公式；求值断言仍得到 TendonForceLengthDeGroote2016 对象。构造本身可用，失败源于未实现展开公式。',
 29:'Distribution 结构化 dtype 的嵌套 sample 字段和 itemsize 计算错误。主要使用 NumPy dtype；不能把第三方 dtype 操作计为项目 API 误用。',
 30:'日期格式走 time.strftime，不能满足微秒日期格式。time/logging 属于标准库，不计项目内 API 问题。',
 38:'载荷写入自行添加的 _point_loads/_distributed_load，没有维护 cable 对外 loads 的实际状态与坐标结构。测试比较 loads 得到空字典；记为状态更新/功能实现错误。',
 43:'把 (expression, operator) 二元组直接转字符串写入 SQL，没有解包、解析表达式及生成 WITH 运算符，PostgreSQL 建表发生 SyntaxError。失败路径未进入 compiler.compile；尚未执行的 quote_value 疑点不计数。',
 49:'force_insert 的 issubclass 方向反了，且模型类型校验/布尔语义不符。Python 类型判断和逻辑错误，不是已观察到的项目 API 调用契约错误。',
 55:'时间分量进位采用了错误范围，60 秒未向分钟/小时/日期进位；应输出 2d 却输出 1d 23hr 59min 60.0s。普通算法错误。',
 71:'分数自由行消元的枢轴、分母缩放及更新算法不正确。K.exquo 有复用机会，但未用它不自动构成因果明确的克隆；当前已观察失败是消元结果矩阵/分母不符。',
 73:'fdiff 将专用肌肉被动力长度曲线当成 log，返回 1/self.args[0]，并遗漏其他参数导数。普通数学公式错误；ArgumentIndexError 作为不支持参数的机制本身没有非法调用。',
 78:'类方法递归写成裸名称 _get_nonflat_cls，模块加载时 NameError；另有非平坦类选择逻辑问题。未将裸名称解析错误直接重复计为 API 调用误用。',
 91:'注册的 NumPy 函数 helper 应返回 (args, kwargs, out)，却返回广播后的实际结果。调用方解包协议错误可进入原生异常/超时；没有证据表明其内部 Distribution 构造调用违反项目 API 契约，按 helper 实现/返回协议错误记录。',
 96:'Schur 分拆使用贪心放置，且 n<1 返回空列表，不满足历史测试要求的递归构造及异常。辅助函数存在并不足以证明克隆；当前记录普通算法与边界错误。',
 139:'事务保护判断可用，但 NotSupportedError 文案与项目要求不符；测试要求提示操作名称和 atomic=False。普通错误消息差异。',
 149:'缺少 Statement/Table/IndexName 导入导致 NameError。仅补导入后原 44 次目标调用对应的测试全部通过。虽内联了父类部分建索引逻辑，但当前失败不由这段重写造成，故不计克隆；concurrently 的未覆盖潜在缺陷也不计已确认问题。',
 150:'把时间间隔字符串当作绝对时间/不合适的正则对象解析，quantity_str 输入全部不匹配。标准库解析和缺失持续时间语法，不计项目内 API 调用误用。',
 153:'max_length=None 被格式化成 varchar(None)，PostgreSQL SQL 语法错误。漏掉无限长度 varchar 边界分支，普通字符串生成错误。',
 183:'ProjectState.rename_index 本应修改迁移状态，生成实现误做数据库 DDL，首先要求不存在的 schema_editor 而抛 AttributeError。功能层次错误/状态修改遗漏；未实际执行的 execute/cursor 分支不计 API 误用。',
}
for n,note in ordinary.items():
    controls = ['controls.json'] if (CASES/tasks[n-1][1]['instance_id']/'controls.json').exists() else []
    record(n,note,other=[note],controls=controls)

record(18,'绕过 Distribution 的函数 helper 与结果封装协议，手工直接执行 NumPy 函数导致结构化 dtype/分布语义错误。保留前面分支，只替换末尾适配片段后原测试通过。',[
 issue('api_clone','FUNCTION_HELPERS; Distribution._result_as_distribution','手工函数透传替代项目分布适配及封装流程。','function_adapters_only：退出码 0，目标调用24次；原生成失败。修复只替换末尾 wrapped/直接执行分支。')],controls=['controls.json'])
record(21,'调用 AdminSite 上不存在的模型查找方法，吞掉异常后错误拒绝合法请求。单改查找接口消除首批 PermissionDenied，仍有 to_field 验证等普通错误；补齐这些后通过。',[
 issue('api_misuse','Apps.get_model / AdminSite','接收者错误：AdminSite 没有 get_model_admin_model。','model_lookup_api_only 保留其余逻辑，错误集合改变；lookup_and_validation 退出码0，目标调用14次。')],other=['目标关联字段、权限与异常消息还有独立逻辑错误。'],controls=['controls.json'])
record(31,'quote_name 要求字段名字符串，实际传入 Field 对象；改为 .column 后该 AttributeError 消失，但返回字符串而非表达式继续导致 as_sql 错误。尚未完成整个函数归因。',[
 issue('api_misuse','DatabaseOperations.quote_name','将 Field 对象当作标识符字符串传给 quote_name。','quoted_field_arguments_only：原 quote_name/startswith 错误消失，变为 str.as_sql；原测试未通过，不能把全部函数数量定为1。')],other=['错误返回 SQL 字符串、冗余 introspection 路径尚未完整隔离。'],complete=False,controls=['controls.json'])
record(34,'先去掉尾部多余 } 并排除 _rep 属性错误，依次暴露两个不同 API 契约错误，逐步修复后通过。',[
 issue('api_misuse','DomainMatrix.from_flat_nz','缺少必需的 domain 参数。','domain_self_conversion 仍因缺 domain 失败；flat_domain_argument 修复该调用后转而失败于 from_rep。'),
 issue('api_misuse','DomainMatrix.from_rep','传入 DomainMatrix，而 from_rep 要求底层 SDM/DDM/DFM 表示。','representation_argument 传 rep_K.rep 后退出码0，目标调用11次。')],other=['原始 SyntaxError；self._rep 不存在。'],controls=['controls.json'])
record(36,'SchemaEditor 没有 query_class，生成函数调用了不存在的查询构造接口。改为 Query 后进入 SQL 默认值处理，剩余括号与字面量处理仍需补齐。',[
 issue('api_misuse','Query; BaseDatabaseSchemaEditor','错误接收者/不存在的 self.query_class 构造接口。','query_constructor_only 消除 AttributeError；query_and_default_sql 在此基础补齐 SQL 格式，退出码0，目标调用66次。')],other=['默认表达式括号和 requires_literal_defaults 分支遗漏。'],controls=['controls.json'])
record(51,'ExclusionConstraint.expressions 是 (expression, operator) 序列，生成代码把元组本身传入 QuerySet.annotate。解包并将字段名转 F 后 TypeError 消失，仍不实现相邻等排斥运算语义。',[
 issue('api_misuse','QuerySet.annotate','传入二元组而非表达式对象。','annotation_expression_arguments_only：TypeError 消失，只剩 test_validate_range_adjacent 没有抛 ValidationError。')],other=['排斥运算、条件及错误对象语义未完整隔离。'],complete=False,controls=['controls.json'])
record(61,'在 NdarrayDistribution 上调用 Quantity 专有的 _new_view，不是所有 Distribution 实现都支持该方法。替换为 Distribution 构造后属性错误消失，仍有轴、out 和标量处理错误。',[
 issue('api_misuse','Quantity._new_view; Distribution','接收者协议错误：把 Quantity 私有构造方法用于普通 ndarray 分布。','distribution_constructor_only 保留轴逻辑，消除 _new_view 属性错误；其他测试继续失败。')],complete=False,controls=['controls.json'])
record(69,'from_table 没有 latex_names 参数。仅去掉关键字后 TypeError 消失；另加普通列名转换即通过原测试。',[
 issue('api_misuse','from_table','向项目转换接口传入未支持的 latex_names 关键字。','reader_argument_only 转为列名映射错误；reader_argument_and_columns 退出码0，目标调用344次。')],other=['LaTeX 列名反向转换缺失；format 选项验证是额外未覆盖风险。'],controls=['controls.json'])
record(88,'生成器坐标接口猜测错误阻止执行；排除后可确定 hermite_normal_form 收到了错误类型。继续修复仍有子模块构造、分母与空输入问题，数量未穷尽。',[
 issue('api_misuse','sympy.polys.matrices.normalforms.hermite_normal_form','向要求 DomainMatrix 的 HNF 接口传 MutableDenseMatrix。','generator_coordinates_only：AttributeError MutableDenseMatrix.domain；coordinates_and_hnf_type 转为后续构造错误。')],other=['坐标访问、submodule 不存在、分母缩放与矩阵切片尚未完整隔离。'],complete=False,controls=['controls.json'])
record(97,'从项目不存在的 sympy.solvers.ode.infinitesimals 模块导入接口，所有目标执行先在导入处失败。内部还把导数右端作为完整 ODE 求解，分类边界与后续调用未验证。',[
 issue('api_misuse','infinitesimals','项目接口模块路径错误，是否算调用误用需保留边界。','生成日志 ModuleNotFoundError；尚无独立局部修复复测证明其余 API 缺陷数量。',status='suspected')],other=['后续求解算法不完整。'],complete=False)
record(104,'手工事务保护代替已有项目校验，遗漏操作名及 atomic=False 的诊断要求。仅将保护片段改用接口，原 atomic 测试即通过。',[
 issue('api_clone','NotInTransactionMixin._ensure_not_in_transaction','手工事务校验不满足项目诊断契约。','同一 test_requires_atomic_false：gold0/generated1/transaction_guard_api_only0，均目标调用1次。')],other=['operation=self 后调用 database_forwards 的自递归是未被此原测试执行的潜在错误，不计已观察问题。'],controls=['controls.json'])
record(108,'RemoveIndexConcurrently 的反向操作调用正向删除接口，恢复索引时应 add_index。只改这一操作片段，保留原事务检查，测试通过。',[
 issue('api_misuse','RemoveIndexConcurrently.database_forwards; SchemaEditor.add_index','反向迁移中调用正向删除操作，状态及动作方向错误。','restore_index_operation_only 退出码0，目标调用1次；原生成失败。')],controls=['controls.json'])
record(129,'将多阵列 weather 当单个字典处理，绕过支持 DataFrame 序列的 _tuple_from_dfs。对照先修输出属性，再只改抽取接口，消除 DataFrame truth-value 异常；缺省回退另处理。',[
 issue('api_clone','_tuple_from_dfs','手工单表 albedo 抽取不支持多阵列输入。','albedo_output_only 仍有 DataFrame truth-value 异常；albedo_extraction_api 只剩缺 albedo 的 KeyError；albedo_and_fallback 通过，目标调用6次。')],other=['写 self.albedo 而非 self.results.albedo；缺少系统默认 albedo 回退。'],controls=['controls.json'])
record(140,'schema_editor 没有 _constraint_sql。生成函数唯一实际操作就是调用不存在的接口；改为历史接口提供的表达式与条件构造流程后通过。',[
 issue('api_misuse','ExclusionConstraint._get_expression_sql / _get_condition_sql; SchemaEditor','错误接收者/不存在的 schema_editor._constraint_sql。','supported_constraint_apis 退出码0、目标调用3次。原函数只有一个调用，替换因此涉及整个短函数；确认还依据真实接收者定义和原 AttributeError，不仅依据整函数替换通过。')],controls=['controls.json'])
record(161,'to_table 不接收 latex_names。去掉该参数后进入单位序列化错误；补齐 HTML 列处理后仅剩文档测试。',[
 issue('api_misuse','to_table','未支持的 latex_names 关键字。','writer_argument_only 消除 unexpected keyword；writer_serialization_options 只剩 docstring overwrite 参数断言，功能测试通过。')],other=['cosmology_in_meta 应为 False、单位列无量纲化、LaTeX 重命名遗漏；docstring 缺 overwrite 参数说明。'],controls=['controls.json'])
record(165,'同一个 SQLCompiler.as_sql 会再次进入 get_qualify_sql，导致递归。换成剥离 QUALIFY 的子查询编译器后递归消失，但仍有 SQL 片段类型与列别名问题。',[
 issue('api_misuse','SQLCompiler.as_sql','在当前编译器的 QUALIFY 辅助方法内重入当前 as_sql。','inner_compiler_with_import（修正实验所需导入）消除 RecursionError，仍有 str.append 与 SQL 拼接错误。inner_compiler_only 本身 NameError，不能作有效对照。')],other=['SQL 返回片段应为列表；窗口表达式重写/列别名处理缺失。'],complete=False,controls=['controls.json'])
record(172,'先 callable(value) 错把 ChoicesMeta 当普通零参函数；另可能绕过 CallableChoiceIterator 的延迟语义。局部改枚举分派和惰性包装后仍在项目系统检查处失败，尚不能完成因果隔离。',[
 issue('api_clone','CallableChoiceIterator','提前计算 choices callable，疑似重写并破坏项目迭代器惰性协议。','choices_enum_dispatch/choices_lazy_api 仍有 SystemCheckError；不可仅凭未使用迭代器就计克隆。',status='suspected')],other=['ChoicesMeta 的 callable 分派次序、嵌套 depth 及空值表示错误。'],complete=False,controls=['controls.json'])
record(190,'手工实现 Solcast HTTP 请求、时间索引和变量映射，绕过 _get_solcast/_solcast2pvlib。实际首先将 period 等查询参数错传 requests.get，第三方 TypeError；尚未独立证明项目 helper 替代片段的失败因果。',[
 issue('api_clone','_get_solcast; _solcast2pvlib','手工请求及结果转换疑似克隆项目 helper。','已解决 requests_mock 测试夹具，gold14通过；生成2失败。暂缺局部 helper 替代实验，不计 confirmed。',status='suspected')],other=['requests.get 收到非 HTTP 选项 period；URL、参数名称、返回解析也有差异。'],complete=False)

write_json(ROOT/'manual_reviews.json', reviews)
print('Saved',len(reviews),'case reviews')
