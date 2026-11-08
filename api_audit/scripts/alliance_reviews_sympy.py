from alliance_review_data import record,issue,audit,b

def main():
    record(135,'该历史 Matrix 尚无 todok，稀疏打印器使用了后续版本接口。只改为已有 row_list 后属性错误消失，仍有 Maple 输出格式差异。',[
        issue('api_misuse','SparseMatrix.row_list / Matrix.todok','调用历史接收者不支持的 todok。','matrix_sparse_api 用 row_list 重建同一字典，接口异常消失；剩打印语法断言，不宣称整个函数通过。',['row_list','_get_matrix'],['expr.todok()'])],other=['输出 Python 风格 Matrix/SparseMatrix，而非 Maple storage 构造语法。'])
    record(139,'在 DomainMatrix.__truediv__ 内再次执行 A/lamda，重入同一项目运算符。仅换成非递归乘法 API 后递归消失，继续暴露 DomainScalar 处理错误。',[
        issue('api_misuse','DomainMatrix.__truediv__ / mul','错误重入当前运算符 API。','division_nonrecursive_api：RecursionError 消失，变为 int/DomainScalar 的 TypeError。',['__truediv__','mul'],['return A / lamda'])],other=['标量域统一、类型转换与除零处理尚未完整验证。'],complete=False)
    record(146,'两个独立问题：调用 DDM 没有的 LUsolve；手工维度检查又误把矩阵列数与 RHS 行数比较，异常协议也不符。',[
        issue('api_misuse','DDM.lu / ddm_ilu_solve','混用普通 Matrix 与 DDM 的求解接口。','ddm_lu_api 修正 LU 调用后只剩兼容性检查失败。',['lu','ddm_ilu_solve'],['a.LUsolve(b)']),
        issue('api_clone','DDM._check','手工兼容性检查没有遵守项目形状/域/异常契约。','ddm_lu_and_check 在上一控制基础只改检查为 _check，原测试通过（15次调用）。',['_check'],['if a.cols','raise ValueError'])])
    record(150,'nilradical_mod_p 是模块函数，而不是 Submodule 方法。改用历史模块接口后转为不受支持的 Submodule 真除法，后续算法尚未归因完成。',[
        issue('api_misuse','nilradical_mod_p','接收者错误：在 Submodule 上调用模块函数。','nilradical_function_receiver 消除 AttributeError，进入 Ip/p 的后续 TypeError。',['nilradical_mod_p'],['H.nilradical_mod_p'])],other=['后续扩大模、饱和和内自同态算法未实现；不能给完整数量。'],complete=False)
    record(151,'把带分母的生成元直接传给整格 represent，违反该转换接口的可表示性前提。统一分母后再构造相应 Submodule，可保留原数学表示。',[
        issue('api_misuse','PowerBasis.represent / Submodule','向整数基表示接口传入尚未清除分母的 ModuleElement。','integral_representations_only 消除 ClosureFailure；integral_and_denominator 修正共同表示后只剩空生成元校验；submodule_empty_guard 全77项测试通过（196次调用）。',['represent','Submodule'],['self.represent(g)','return Submodule'])],other=['缺少空生成元 ValueError；共同分母同时要传给 Submodule，是同一表示根因，未重复计数。'])
    record(152,'DomainMatrix[i,j] 返回 DomainScalar，并非 Domain 原生元素；生成代码直接传给域判符号/取模逻辑。',[
        issue('api_misuse','DomainMatrix.__getitem__ / DomainScalar.element','误解矩阵索引 API 的返回类型。','domain_scalar_elements 消除 DomainScalar 比较 TypeError；hnf_remainder_condition 再修数学判据后通过，整数域守卫变体也通过。',['DomainScalar','__getitem__'],['dm[i, i]','dm[i, j]'])],other=['HNF 要求 0<=a<d，而不是 a 能被 d 整除；缺少整数域前提。'])
    record(153,'PrimeIdeal(ZK,p,alpha,f) 要求正确的最大整环、二元生成表示与剩余次数，生成调用只有错误的三个实参。',[
        issue('api_misuse','PrimeIdeal.__init__','构造器缺 f 且参数角色/alpha 类型不符，同一调用根因计1。','prime_ideal_constructor 仅计算此构造调用所需 alpha/f 并修参数，原测试通过（32次目标调用）。',['PrimeIdeal','_two_elt_rep'],['PrimeIdeal(I, p, ZK)'])])
    record(154,'round_two 返回 (ZK,dK) 元组，生成代码把它当有 ZK 属性的对象。只修返回处理后首批异常消失，仍有不存在的分解 helper。',[
        issue('api_misuse','round_two','错误读取项目 API 的返回协议。','round_two_return_protocol 解包元组后消除 tuple.ZK；剩 prime_decomp_maximal_ideal/nonmaximal_ideal 的 NameError，未完成整函数归因。',['round_two'],['round_two(T, radicals={p: radical}).ZK'])],other=['分解算法与 helper 版本名称、形式条件校验不完整。'],complete=False)
    record(157,'多处导入路径不存在；排除它们后，AlgebraicNumber 上又调用没有的 degree，实际次数接口位于 minpoly。',[
        issue('api_misuse','AlgebraicNumber.minpoly / Poly.degree','把 Poly 的 degree 方法用到 AlgebraicNumber 接收者。','isomorphism_imports_removed 暴露 degree AttributeError；isomorphism_degree_receiver 修正后进入错误算法的断言失败。',['AlgebraicNumber','degree'],['a.degree()'])],other=['旧版本不存在 utilities/subfield 等导入路径；PSLQ 被误写成 isolate，异常被吞掉；未穷尽后续 API 问题。'],complete=False)
    record(163,'Body 的 frame 不表示它一定是刚体；在非刚体 Body 上读取惯量接口，访问未初始化 _inertia。只改用 is_rigidbody 前提后原测试通过。',[
        issue('api_misuse','Body.is_rigidbody / inertia','没有满足惯量接口的刚体前置条件。','body_kind_guard 保留 RigidBody 构造及其他代码，仅改判别条件，10项项目测试通过。body_inertia_precondition 是未改变代码的无效早期实验，不作因果证据。',['Body','inertia'],["getattr(body, 'frame'","body.inertia"])])
    record(164,'两个独立问题：LLL 的 delta 需要有理域元素；lll_transform 返回两个矩阵，却按单个矩阵调用 to_Matrix。',[
        issue('api_misuse','DomainMatrix.lll_transform(delta)','将 Python float 交给该历史有理域运算接口。','lll_delta_type 转换为 QQ 后消除 PythonMPQ/float 比较错误，暴露元组返回处理错误。',['lll_transform'],['lll_transform(delta=delta)']),
        issue('api_misuse','DomainMatrix.lll_transform return protocol','把 (basis,transform) 元组当单个 DomainMatrix。','lll_tuple_result 只解包返回值并分别 to_Matrix，原 test_lll 通过。',['lll_transform','to_Matrix'],['.to_Matrix()'])])
    record(165,'ImplicitRegion 没有多项式的 as_expr，应使用该项目类型的 equation。只修接收者接口后2维属性异常消失，仍有维数/搜索算法错误。',[
        issue('api_misuse','ImplicitRegion.equation','在 ImplicitRegion 上使用它没有的 as_expr。','implicit_region_expression 消除 as_expr AttributeError，仍因强制 x,y 解包而不能处理1维输入。',['ImplicitRegion'],['self.as_expr()'])],other=['只实现二维搜索，没有一维/三维情况与正规点条件，搜索范围/实数性也不同。'])
    record(173,'手工单纯形算法错误处理负 RHS 和可行域。先单独修输出列表协议，仍有原 LP 测试失败；再只替换算法核心为历史 _simplex，测试通过。',[
        issue('api_clone','_simplex','手工重写单纯形过程，错误改变不等式的可行域。','simplex_output_lists_only 仍失败；simplex_internal_api 保留矩阵输入转换、参数验证，只替换求解与基变量读取，原测试通过（5次调用）。',['_simplex'],['for i in range(m)','def pivot'])],other=['原返回 Matrix 而非列表，是独立返回协议错误。'])
    record(179,'先排除 real/imag 与历史 x/y 坐标成员不符的问题，手工构造/强制转换操作数仍不能处理受支持的输入。项目 _get_xy 可完成归一化。',[
        issue('api_clone','GaussianElement._get_xy','手工高斯数操作数归一化不遵守项目支持与 NotImplemented 协议。','gaussian_member_names 仍失败；gaussian_operand_api 仅替换操作数归一化，保留复数商及 round 算法，原测试通过（13次调用）。',['_get_xy'],['if not isinstance(other','self.__class__(other)'])],other=['坐标成员名错误；未声称当前测试证明所有浮点精度/舍入边界正确。'])
    record(180,'把 sqrt 模块名原样拼接进输出，绕过 _module_format 的名称格式及导入登记。只改格式接口消除一项失败，负半次幂分支遗漏独立存在。',[
        issue('api_clone','CodePrinter._module_format','手工模块函数名拼接破坏打印器配置/依赖登记协议。','power_module_format_call 将 test_PythonCodePrinter 从失败变通过；test_sqrt 仍在负半次幂处失败。早期 power_module_format_api 未实际改代码，不作有效对照。',['_module_format'],["(sqrt, self._print(expr.base))"])],other=['没有输出负半次幂的倒数 sqrt 形式，普通打印规则遗漏。'])
    record(183,'AssocOpDispatcher 没有 register，真正的注册对象是内部 Dispatcher。仅修正两处接收者后通过。',[
        issue('api_misuse','Dispatcher.add','把内部调度器注册接口猜成外层 register。','dispatcher_register_receiver 改为 self._dispatcher.add，原4次调用所在测试通过。',['AssocOpDispatcher','add'],['self.register('])])
    record(184,'历史 ecm_one_factor 不接受 seed 关键字；种子需要设置到模块随机源。只修 helper 调用后原 slow 测试通过。',[
        issue('api_misuse','ecm_one_factor','传入不存在的 seed 关键字。','ecm_factor_arguments 保留手工试除/栈处理，正确设置种子并去掉该关键字，原 test_ecm 通过（10次调用）。',['ecm_one_factor'],['seed=seed'])])
    record(188,'先修 rot_type 大小写后，分别证实旋转角度与参考系角色两项 API 误用。两步控制最后使原测试全部通过。',[
        issue('api_misuse','ReferenceFrame.orient','没有提供默认 coordinates，而把 None 作为 BODY/SPACE 旋转角度。','joint_rotation_type_only 出现 angles None TypeError；joint_rotation_angles 消除此错误，只余两个姿态断言。',['orient'],['amounts = self._amounts']),
        issue('api_misuse','Joint.child_interframe / parent_interframe; ReferenceFrame.orient','将刚体 frame 当关节 interframe 定向，错误接收者和父参考系角色破坏配置偏置。','joint_interframes 仅修双方参考系角色，原5项测试通过（11次目标调用）。',['orient','SphericalJoint'],['parent = self._parent.frame','child = self._child.frame'])],other=['rot_type 字符串未按大小写归一化。'])
    record(189,'先查询未建立的点位置关系；普通速度符号修正后，又有参考系参数与手工刚体速度传输的独立问题。互补控制表明后两项都必须修正。',[
        issue('api_misuse','Point.pos_from','在 set_pos 建立连接之前查询两点位置。','joint_position_precondition 消除 No Connecting Path，后续进入速度数值断言。',['pos_from','set_pos'],['child_point.pos_from']),
        issue('api_misuse','Point.set_vel / vel','将速度记录在 parent_interframe，却随后按 parent.frame 使用，破坏该项目速度查询上下文。','joint_velocity_transport_api 只有传输 API 仍失败；joint_reference_frame_and_transport 修为相同父参考系后通过。',['set_vel','vel'],['child_point.set_vel(parent_interframe']),
        issue('api_clone','Point.v2pt_theory','手工把 child_point 速度复制给 masscenter，遗漏刚体旋转导致的速度项。','joint_reference_frame_only 已修其他已知条件仍在 masscenter 速度失败；加 v2pt_theory 的 joint_reference_frame_and_transport 原两项测试通过。',['v2pt_theory'],['child_masscenter.set_vel(parent_frame'])],other=['将坐标时间导数当作独立广义速度，需单独改用 planar_speeds。'])
    record(197,'两个独立接口错误：construct_domain 接收到嵌套系数列表；修正后又调用 DomainMatrix 没有的 from_sympy。',[
        issue('api_misuse','construct_domain','参数形状错误，输入应为展平的 SymPy 系数序列。','construct_domain_flat_arguments 消除 list.is_Rational，转为 from_sympy 不存在。',['construct_domain'],['construct_domain(data']),
        issue('api_misuse','DomainMatrix.from_flat_nz','使用该类型没有的 from_sympy 重建接口。','construct_domain_and_rebuild 改用保存元数据的 from_flat_nz，原10项测试通过（11次目标调用）。',['from_flat_nz'],['self.from_sympy'])])
    record(200,'_eval_evalf 收到二进制位精度，而 Expr.evalf 接收十进制位数。只转换精度单位后原测试通过。',[
        issue('api_misuse','Expr.evalf / prec_to_dps','把二进制位数当十进制精度传给系数 evalf。','evalf_precision_conversion 仅改 coeff.evalf 的精度，2项测试通过（4次目标调用）。',['evalf','prec_to_dps'],['coeff.evalf(prec)'])])
    audit.snapshot()

if __name__=='__main__':main()
