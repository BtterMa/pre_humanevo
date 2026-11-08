from alliance_review_data import record,issue,audit,b

def main():
    ordinary={
52:'MigrationRecorder.Migration 应返回 ORM 模型，生成实现却继承迁移操作容器 migrations.Migration，没有 _meta。原补丁未覆盖，补充既有 ExecutorTests.test_run 后确认此行为错误。当前是模型构造/功能选择错误，不把类声明误认作错误调用某个方法。',
103:'没有尊重 exploded 配置，将标准库 IP 对象直接 str 化，丢失完整 IPv6 展开格式。未调用错误的 marshmallow 内部 API。',
107:'引入额外线性化辐射散热分母，与项目定义的 Faiman-rad 模型不同；普通数学公式错误。只调用第三方 NumPy，没有已执行的项目 API 误用。',
108:'cosd 名称未导入，项目实际经 tools.cosd 使用。irradiance_cosine_name_only 只修该名称、保留手写 DNI 计算即通过全部5次调用的测试，故 DNI API 仅为复用候选，不计克隆。',
109:'np.where 后没有恢复 pandas.Series/标量输入类型，数值公式本身与项目一致。返回类型/元数据保留遗漏，NumPy/pandas 不属于项目内部 API。',
110:'用经验有效角度模型替代要求的天空/地面解析积分，数值断言不符。没有项目 API 接口调用错误证据，属于数学模型错误。',
112:'只遗漏太阳天顶角>=90时的气团质量上限。airmass_boundary_only 保留手写公式，仅补边界处理就通过8次调用所在测试，不计 get_relative_airmass 克隆。',
115:'optimize 未导入（模块实际导入 minimize）；还将优化结果对象错误裁成 .x，xtol=None/失败消息处理不符。SciPy 属于第三方，不计项目 API 误用。',
117:'把 ghi 转 ndarray 后再判断它是否 Series，永远不返回所需 DataFrame。orgill_output_frame 仅修输出索引类型即通过；clearness_index 的替代不是当前失败必要条件，不计克隆。',
122:'标准库 time.strftime 不支持 %f，未实现微秒日期格式兼容。标准库 API 排除在本次项目 API 计数外。',
124:'用 levelno < disable 而不是 logger.isEnabledFor 判定日志开启，遗漏相等边界及无效字符串。logging 属于标准库；本次没有项目 API 调用误用。',
126:'把计算指定分位点误写成每条观测的百分位排名，缺少 percentile 列且输出长度错误。NumPy/pandas 计算与数据结构语义错误。',
127:'从文本冒号猜测代码语言，忽略角色 options 中 language/highlight 设置；当前 Sphinx 输出不匹配。节点操作来自第三方 Docutils，不计内部 API 问题。',
128:'应补充 type/rtype 文档字段，却把类型字符串直接插入正文，导致渲染内容与结构错误；普通文档生成逻辑。所用节点接口属于第三方 Docutils。',
134:'Maple 幂语法用 ** 而非 ^，又引用未定义 rational；根号/矩阵幂格式不符。_print/parenthesize 调用形态合法，属于目标语言格式及名称错误。',
136:'把重复求导变量逐个列出，没有输出 Maple 的 x$order 格式。读取 Derivative.variables 本身合法，属于打印语法错误。',
138:'CoordSysCartesian 并无 _r/_theta，且方法应更新 _h1/_h2/_h3 而非仅返回元组；普通坐标映射与状态更新错误。',
155:'logaddexp 的导数误写成参数位移后的原函数，并遗漏第二个参数导数。构造器接受这些参数，失败为数学公式而非构造 API 契约错误。',
156:'把域嵌入可能性错误限制成次数和判别式相等，排除了合法嵌入/同构。多项式 degree/discriminant 接口有效，判定算法错误。',
160:'把 MatrixGammaDistribution 的密度当多元 Student-t，引用不存在 mu/sigma/dof 和未导入 Matrix。整个概率模型错误，不把未执行到的矩阵方法机械计 API 缺陷。',
170:'Schur 分拆的硬编码界和贪心算法不符合历史断言；既有辅助函数可复用，不足以证明重写部分造成何种独立 API 克隆。参考分拆本身有历史语义局限，本项仅确认测试行为差异。',
171:'拒绝合法 SymPy Integer/整值数字，并将数论条件的指数配对写反。手工试除分解可以复用 factorint，但该分解本身未证明导致当前失败；记录输入与数学判定错误。',
172:'Mathematica Slot(1) 并非普通 free_symbol，生成 Lambda 没有相应参数绑定。Lambda 接受空参定义，当前是占位符解析/绑定逻辑错误。',
175:'NumPy 打印器应产生 numpy.fromfunction，生成实现却输出符号 FunctionMatrix 构造样式。_print 接口可用，输出表达式/目标语言逻辑错误。',
177:'肌肉被动力长度曲线 fdiff 被误当作 log 导数 1/x，并遗漏其他参数导数。普通数学错误。',
178:'把 Derivative 的 doit 实现放到肌腱力长度函数，访问不存在 expr/variable_count；没有展开实际公式。整体功能和对象结构假设错误。',
181:'旁心坐标括号和侧边/顶点对应与历史测试断言不同。Point 构造器调用有效，没有项目 API 契约错误。参考公式自身的运算优先级也可疑，本项不把参考当数学正确性证明。',
186:'WeldJoint 不是包含 _joints/_system 的多关节系统，首先访问 _joints 失败；实际焊接关节速度关系未实现。未执行到的 v2pt_theory 不计已确认 API 问题。',
187:'返回单个替换列表而非 (replacements, outputs)，且丢失结果符号与释放顺序。free_symbols 接口合法，当前为返回协议/数据流算法错误。',
190:'伯努利数递推采用 B1=+1/2，与目标多项式要求的 -1/2 约定不符，负阶边界也错误。dup_integrate/dup_mul_ground 参数有效，普通数学约定错误。',
194:'只处理顶层三元组，没有遍历表达式内部 Sum 并替换无穷上下界，导致后端仍用浮点/无穷作为 range 边界。功能遗漏，不因没有调用 find/subs 就计克隆。',
195:'分数自由 RREF 的枢轴不必为1，生成基底却固定自由变量系数为1，测试要求为 pivot_val。A.new 的数据结构/形状有效，普通线性代数算法错误。',
196:'消元的分母和枢轴缩放不正确，普通 / 还引入浮点。K.exquo 可复用但不能修复当前矩阵/分母不一致，不计未经因果证明的 API 克隆。',
198:'把点载荷直接写到 _loads 顶层，没有维护 point_load 子字典和独立位置映射；边界判断也不符。状态结构/载荷模型错误。',
199:'只返回模 p 的基本原根，没有枚举其全部 p^e 提升，输出数量/集合不符。_primitive_root_prime_iter 调用有效，提升枚举算法遗漏。',
    }
    for n,note in ordinary.items():record(n,note,other=[note])
    record(2,'补充既有 FLRW 等价测试后执行到此属性：旧版本没有 nonflat。改用 _nonflat_cls_ 后依次暴露 signature 未导入与 ndarray 比较错误。',[
        issue('api_misuse','FlatCosmologyMixin._nonflat_cls_','把不属于该历史版本的 nonflat 属性当作构造类。','nonflat_receiver_only 消除属性异常；nonflat_and_signature_import 继续暴露数组真值比较错误，尚未穷尽归因。',['_nonflat_cls_'],['self.nonflat'])],other=['signature 未导入；数组参数比较采用标量 if。'],complete=False)
    record(111,'手写单表 albedo 抽取不支持多阵列 weather，绕过已有 _tuple_from_dfs。',[
        issue('api_clone','_tuple_from_dfs','把 weather 序列当作单个 dict 重写列抽取。','albedo_output_only 排除结果属性位置错误后仍 tuple[str] 失败；albedo_table_api 消除该错误只剩缺省 KeyError；albedo_default_fallback 全部通过。',['_tuple_from_dfs'],["weather['albedo']"])],other=['应写 self.results.albedo；缺少系统默认值回退。'])
    record(113,'请求 helper 调用参数字典没有沿用项目查询约定（format/api_key），原 mock 请求不匹配。补齐查询参数后又暴露 DataFrame 未包装 metadata 二元组。',[
        issue('api_misuse','_get_solcast','参数字典是否构成严格项目 API 契约违反，仍需区分请求约定与过度具体的 mock。','solcast_query_only 消除 NoMockAddress；solcast_query_and_metadata 原测试通过。但未验证真实服务在省略这些查询字段时的兼容行为，保留 suspected。',['_get_solcast'],["return _get_solcast"],status='suspected')],other=['返回值应为 (data, metadata)，不是 helper 的裸 DataFrame。'],complete=False,limitations=['测试使用项目自带 requests_mock；没有把 mock 请求差异单独等同于已确认 API 误用。'])
    record(114,'手工物理模型/残差和输入权重处理疑似可复用 physical/_residual，但首先把 weight 函数强转浮点；返回协议也整体不符。',[
        issue('api_clone','physical / _residual','手工物理模型是否构成失败型 API 克隆尚未单独隔离。','原测试首先 TypeError float(function)，优化、模型参数顺序、返回三元组仍有多处功能错误，未计 confirmed。',['physical','_residual'],['def residual','physical_iam'],status='suspected')],other=['权重本应为 callable；目标应返回残差函数、猜测和边界，而非已优化的 n 与 callable。'],complete=False)
    record(119,'排除不存在 local_names 的静态属性后，调用同类没有的 _should_repr_global_name。改为现有模块函数后当前测试通过。',[
        issue('api_misuse','_should_repr_global_name','把模块级 helper 当成 AssertionRewriter 实例方法。','assertion_locals_placeholder 仅用空集合推进，暴露方法 AttributeError；assertion_global_helper_receiver 修正接收者后通过11项测试。空集合只是诊断占位，非对全部重写场景的功能证明。',['_should_repr_global_name'],['self._should_repr_global_name'])],other=['local_names 不存在；运行期变量显示与重写期名称的建模还有未覆盖风险。'])
    record(120,'两个独立问题：错误使用 fail 表示调用错误；手工弃用警告重写没有复用项目格式化接口。两条对照分别保留另一错误，合并后通过。',[
        issue('api_misuse','pytest.fail / UsageError','将参数使用错误报告成测试断言失败，违反调用方期望的错误协议。','usage_error_api 修正错误接口后仅剩警告文本测试；warning_and_usage_apis 最终通过。',['fail','UsageError'],['fail(f']),
        issue('api_clone','KEYWORD_MSG_ARG.format / UnformattedWarning.format','手工警告模板不符合项目统一消息约定。','warning_format_api 消除弃用警告测试失败，仍保留 fail/skip 互斥参数错误；两处修复后原11项测试通过。',['KEYWORD_MSG_ARG','UnformattedWarning'],['PytestDeprecationWarning('])])
    record(123,'ExceptionInfo 没有 _check_match；仅替换成该版本的异常字符串 API 与正则检查，原测试通过。',[
        issue('api_misuse','ExceptionInfo._stringify_exception','调用不存在的项目匹配 helper。','exception_stringify_api：退出码0，16次目标调用；递归深度与其他逻辑未改。',['_stringify_exception'],['self._check_match'])])
    record(125,'KDE._fit 要求 data 与 orient；生成代码仅传一列 Series，缺少参数。修正后还有带宽与 gridsize=None 处理错误。',[
        issue('api_misuse','KDE._fit','参数数量/形态不符合项目拟合接口。','kde_fit_arguments 消除缺 orient 的 TypeError；kde_fit_covariance 改读实际拟合协方差，kde_and_no_grid 再加无网格分支后通过31次目标调用。',['_fit'],['self._fit(vals)'])],other=['Scotts 因子乘未加权标准差不能代替配置后的拟合协方差；缺 gridsize=None 分支。'])
    record(130,'连续调用该转换类不存在的 free-index、tensor-element 和乘积索引 helper。局部推进证实接口族不属于历史类，转换算法仍未实现。',[
        issue('api_misuse','_ConvertArrayToIndexed / _get_array_element_or_slice','假定存在一组未定义的实例转换 helper。','array_free_indices_placeholder 暴露下一 _get_tensor_element；array_leaf_api 使用现有叶节点 API 后转为 _get_indices_Mul。同组接口假设按一个已确认根因下限记录，不机械把每个名字重复计数。',['_ConvertArrayToIndexed','_get_array_element_or_slice'],['_get_free_indices_rec','_get_tensor_element','_get_indices_Mul'])],other=['TensorProduct/Contraction 等算法方向错误，返回对象类型尚未全部隔离。'],complete=False)
    record(137,'使用该历史源码中不存在的 plot_factory 与 plot_contour 模块，原测试在导入阶段失败；后续 check_arguments 的新版本调用也有疑点。',[
        issue('api_misuse','plot_factory / check_arguments','疑似使用其他版本的绘图 API。','参考通过后生成 ImportError plot_factory；未通过删除导入/整函数换金标来强行确认后续独立数量。',['check_arguments','ContourSeries','Plot'],['plot_factory','check_arguments(args, 2'],status='suspected')],other=['模块导入/版本名称错误；参数解包与 show 行为仍待验证。'],complete=False)
    record(149,'把 Poly 当作具有 mod/symbol/dom 的其他代数对象。局部修正前两个名称后仍失败于 dom；算法还返回错误类型。',[
        issue('api_misuse','Poly','公开多项式属性接口/接收者对象假设错误的具体计数仍待隔离。','dedekind_polynomial_attributes 从 Poly.mod 转为 Poly.dom AttributeError，未得到独立完整调用契约修复。',['Poly'],['T.mod','T.symbol','T.dom'],status='suspected')],other=['Dedekind 判据与返回值应为 (U_bar,m)，不是 (bool,n)。'],complete=False)
    record(158,'AlgebraicNumber 没有 ext。排除该名称后仍没有在扩域中分解，某些嵌入测试继续失败；尚不能区分完整接口误用数量与算法问题。',[
        issue('api_misuse','AlgebraicNumber / factor_list','代数数表示与分解域的接口假设待进一步验证。','algebraic_number_ext_name 消除 AttributeError 并修复一个测试，仍有域嵌入断言失败。',['AlgebraicNumber','factor_list'],['b.ext','factor_list()'],status='suspected')],other=['分解缺少 extension=b；返回像和实嵌入符号选择不完整。'],complete=False)
    audit.snapshot()

if __name__=='__main__':main()
