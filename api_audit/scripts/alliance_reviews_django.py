from alliance_review_data import record, issue, audit, b

def main():
    ordinary={
56:'instance_lookups 不是自动存在的注册表；首次注册前遗漏初始化字典。当前是容器初始化遗漏，没有调用错误的注册 API，也没有手工重写复制流程。',
60:'仅预取关联不支持的 NotSupportedError 提示少了 Using 前缀；现有其他迭代测试通过。没有沿用上一轮不存在 _aiterator 的误用标签。',
63:'忽略 self.condition，直接读取尚未构建条件的 query.where，生成无 WHERE 的排斥约束而误拒绝合法数据。属于条件构造功能遗漏，不因缺少 build_where 一次调用就认定克隆。',
64:'把 ExclusionConstraint 当作有 fields 的唯一约束，首先不存在 fields；整体生成了另一类约束的逻辑。当前测试未执行到 _create_unique_sql，不能仅凭静态错误调用判断数量。',
77:'models.NOT_PROVIDED 的 models 名称不存在；排除后剩 allowed_default、required_db_features 和错误消息检查不符。没有观察到 resolve_expression 的项目参数契约错误，属于字段默认值校验逻辑错误。',
88:'不存在 altered_db_table_comment，且未比较新旧模型状态以产生实际变更；OperationDependency 也是该版本不存在的名称。属于生成过程/版本名称与功能遗漏，未确认 API 调用失败因果。',
91:'把聚合排序列表 self.ordering 误写成单一 self.expression，ArrayAgg 没有该属性。没有对排序表达式执行必要处理；普通数据结构与功能错误。',
98:'对 Round 使用通用多输入混合类型推断，错误地把精度参数的 IntegerField 算入输出类型；FieldError 名称又未导入。get_source_fields 自身有效，失败来自推断算法而非该 API 契约。',
99:'返回 Python list 而非已解析的 ExpressionList，且遗漏 IndexExpression 包装。resolve_expression 接收的是有效 Query；没有上一轮 Manager.query 的 API 接收者错误。',
101:'_path 导入位置错误且后续把函数当作 isinstance 的类型；没有识别必须 as_view 的 View 类。名称与类型判断/功能错误，未把导入错误直接确认作已执行的项目方法误用。',
104:'已消除评测替换重复 @classmethod 的问题并重跑。真正剩余失败是生成 Schema 默认加入全局注册表，未设置 Meta.register=False。类型构造调用有效，属于 from_dict 的配置/行为遗漏。',
    }
    for n,note in ordinary.items():record(n,note,other=[note])
    record(9,'直接把 NumPy 函数分派到 self 重入 hook；排除默认分支自递归后，手写适配仍不满足 Distribution helper 协议。',[
        issue('api_clone','FUNCTION_HELPERS / Distribution._result_as_distribution','手工数组函数适配绕过注册转换器及分布结果封装。','fallback_super_only 仍失败；helper_and_super 保留其他分支，仅增加注册 helper 路径后原测试通过（24次调用）。',['FUNCTION_HELPERS','_result_as_distribution'],['array_like =','return function(*args','supported_reductions'])],other=['默认分支直接调用正在分派的 NumPy 函数造成递归/超时。registered_helper_branch 单独仍超时，不能作为通过证据。'])
    record(10,'不区分标量/已有 Distribution 而强制构造 Distribution，首先使 geocentric 测试因形状失败。加构造前置条件后该错误消失，但 geodetic gufunc 还有返回协议错误。',[
        issue('api_misuse','Distribution.__new__','向要求样本轴的 Distribution 构造器传标量/不需封装的结果。','distribution_constructor_guard 消除 geocentric 的 reshape 错误；constructor_axis_and_list 后 geodetic 仍失败，完整归因未结束。',['Distribution'],['return Distribution(result)'])],other=['gufunc 轴、out/list 协议与额外类型检查尚有未隔离的错误。'],complete=False)
    record(47,'GeneratedField.generated_sql 要求一个 connection 参数；生成函数把 SchemaEditor 和 field 作为两个参数。只修调用后进入缺失 GENERATED ALWAYS SQL 包装的普通错误。',[
        issue('api_misuse','GeneratedField.generated_sql','参数个数和接收连接类型错误。','generated_sql_call_only 消除原 TypeError；generated_sql_call_and_clause 补齐 SQL 片段包装后通过（25次调用）。前两个带 argument 名称的实验误改了函数签名，已弃用，不作证据。',['generated_sql'],['generated_sql(self, field)'])],other=['缺少 SQL 生成列包装和持久化/参数插值。'])
    record(51,'依次证实两个项目接口错误；修正后仍返回字符串，未满足调用方表达式协议，完整归因尚未完成。',[
        issue('api_misuse','DatabaseOperations.quote_name','将 Field 对象传给要求标识符字符串的 quote_name。','join_field_names_only 改为 .column 后该错误消失，转入下一不存在接口。',['quote_name'],['quote_name(lhs_field)','quote_name(rhs_field)']),
        issue('api_misuse','Field.db_type / DatabaseOperations._get_column_type','调用后端没有的 _get_column_type。','join_types_api 用 Field.db_type 替换这两处，消除接口异常，继续暴露 str.as_sql。',['db_type'],['_get_column_type'])],other=['结果不是 Col/Cast 表达式，后续 SQL 协议错误尚未全部隔离。'],complete=False)
    record(54,'在 get_qualify_sql 内再次调用当前编译器 as_sql，造成调用环；只换成已剥离 QUALIFY 的子查询编译器后递归消失。',[
        issue('api_misuse','SQLCompiler.as_sql','重入当前编译器，而非编译独立子查询。','qualify_inner_compiler 后不再 RecursionError，转为 SQL 片段返回类型/语法错误。',['as_sql','get_qualify_sql'],['self.as_sql'])],other=['错误传递 as_sql 参数、窗口引用重写和返回片段协议未完成归因。'],complete=False)
    record(59,'BaseIterable 没有 _generator 方法，应使用其 __iter__ 接口。修正后暴露 asyncio 名称与线程调度的独立问题。',[
        issue('api_misuse','BaseIterable.__iter__','调用不存在的 self._generator。','iterator_receiver_only 消除 AttributeError；iterator_and_asyncio_import 继续暴露数据库锁/线程调度问题。',['BaseIterable','__iter__'],['self._generator()'])],other=['缺少 asyncio 导入；to_thread 调度不保持原有 thread-sensitive 迭代上下文。'],complete=False)
    record(61,'IndexName 接受 table、columns、suffix、create_index_name 四个参数，不能另传第五个 quote 函数。',[
        issue('api_misuse','IndexName.__init__','构造器多传参数，未将 quote 逻辑纳入名称回调。','indexname_constructor_contract 只修此构造及回调，原测试通过（14次调用）。',['IndexName'],['return IndexName'])])
    record(62,'两个独立错误：把约束当 Expression 读取子节点；随后将未解析的 F/字段名传给 SQL 编译接口。分步修正后只剩漏写 WITH 运算符。',[
        issue('api_misuse','ExclusionConstraint / get_source_expressions','在没有该 Expression 方法的约束接收者上调用。','constraint_expression_source 改读取约束二元组后，转为 F/str 没有 as_sql。',['ExclusionConstraint'],['self.get_source_expressions()']),
        issue('api_misuse','Expression.as_sql / SQLCompiler.compile','没有先 resolve_expression，就编译字段名或 F 表达式。','constraint_expression_resolution 消除 as_sql 属性错误，剩 SQL 缺 WITH 的语法错误；constraint_expression_operator 最终通过。',['resolve_expression','compile'],['expr.as_sql','compiler.compile(expr)'])],other=['SQL 片段遗漏 WITH operator，普通格式构造错误。'])
    record(70,'表达式分支把 Replace 的文本参数当成字段引用，没有用 Value 包装或给 CharField 输出类型。',[
        issue('api_misuse','Replace','参数没有遵守项目表达式接口的字面量/字段引用契约。','uuid_replace_arguments 消除表达式分支错误，直接值仍失败；uuid_direct_and_expression 再修直接值处理后全部通过（17次调用）。',['Replace','Value'],["Replace(self.rhs, '-', '')"])],other=['把直接 RHS 字符串逐字符变成 list，不能保持原查询值。'])
    record(73,'先去掉末尾多余 } 排除 SyntaxError，再观察到不存在的 self._timestamp 调用。',[
        issue('api_misuse','get_migration_name_timestamp','把模块级时间戳 API 猜成 Migration 的 _timestamp 方法。','migration_syntax_only 出现 _timestamp AttributeError；migration_timestamp_api 修正该调用后剩单操作 fragment=None 的逻辑错误。',['get_migration_name_timestamp'],['self._timestamp()'])],other=['原始 SyntaxError；migration_name_fragment=None 时没有使用回退名称。'])
    record(74,'SchemaEditor 没有 query；应为 field.model 构造 Query 再取得编译器。',[
        issue('api_misuse','Query.get_compiler','把 SchemaEditor 当成已有 Query 的接收者。','default_query_receiver 消除 AttributeError，继续在 SQLite 默认 SQL 参数/括号处理处失败。',['Query','get_compiler'],['self.query.get_compiler'])],other=['遗漏默认表达式括号和 requires_literal_defaults 分支。'])
    record(79,'手工从 restricted_objects 批量移除对象，把内部按字段分组的 dict 当成 set。用项目已有 set 清理接口替换该区域后通过。',[
        issue('api_clone','Collector.clear_restricted_objects_from_set','手工重写限制清理，破坏内部 dict-of-sets 结构。','restricted_objects_api 保留 model 守卫，只替换清理区域，原测试通过（17次调用）。',['clear_restricted_objects_from_set'],['.difference(qs)'])])
    record(80,'两个不存在的异步方法分别使静态资源成功路径和404路径失败；分步修正两处绑定后通过。',[
        issue('api_misuse','StaticFilesHandlerMixin.serve','调用该历史类没有的 serve_async。','static_serve_api_only 修为 sync_to_async(self.serve)，成功路径通过，404路径转而失败于下一接口。',['serve'],['self.serve_async']),
        issue('api_misuse','response_for_exception','调用不存在的实例方法 get_response_for_exception_async。','static_serve_and_exception_apis 用现有响应 API 的异步适配，原测试通过（7次调用）。',['response_for_exception'],['get_response_for_exception_async'])])
    record(82,'排除未导入 FieldError 后，证实在没有条件时把 None 当作 Q 接收者调用 check；加守卫消除接口异常后仍不检查实际排斥冲突。',[
        issue('api_misuse','Q.check','没有检查可选 condition，就在 None 上调用项目条件检查接口。','constraint_error_import_only 仍为 NoneType.check；constraint_condition_guard 转为 ValidationError 未抛出。',['check'],['self.condition.check'])],other=['未导入 FieldError；排斥运算/查询校验整体缺失。'],complete=False)
    record(87,'使用集合差与并集拼 XOR，没有满足 compound query 对切片/排序的前置条件。先归一化输入，再补运算符操作数守卫后通过。',[
        issue('api_misuse','QuerySet.difference / union','把当前后端不支持的带 LIMIT/OFFSET/排序的查询送入 compound query。','xor_setop_preconditions 消除数据库组合查询错误，剩 combined queryset 未被拒绝；xor_and_operand_guard 通过（13次调用）。',['difference','union'],['self.difference(other).union'])],other=['缺少 ^ 运算符对两侧 combined queryset 的守卫；仅缺少一次守卫调用不额外算克隆。'])
    audit.snapshot()

if __name__=='__main__':main()
