"""Explicit findings for this generation, keyed by instance_id."""
import json
import alliance_audit as audit
audit.configure()
import batch_audit as b

def issue(kind,api,root,evidence,symbols=(),needles=(),status='confirmed'):
    return dict(category=kind,status=status,api=api,root_cause=root,evidence=evidence,
                api_symbols=list(symbols),code_needles=list(needles),
                api_availability='精确 base_commit 加任务源码补丁；见 contract_evidence.json，不使用未来版本 API。')

def record(n,note,issues=(),other=(),complete=True,limitations=(),reuse=()):
    ident=b.load_tasks()[n-1][1]['instance_id'];path=b.ROOT/'reviews.json'
    reviews=json.loads(path.read_text()) if path.exists() else {}
    e=json.loads((b.CASES/ident/'batch_execution.json').read_text())
    assert e['stages']['gold']['returncode']==0, (n,'reference not passing')
    assert e['stages'].get('generated',{}).get('returncode')!=0,(n,'not a differential failure')
    reviews[ident]=dict(review_status=('confirmed_api_issue' if issues else 'other_error_attributed') if complete else 'partially_attributed',
                       attribution_complete=complete,note=note,issues=list(issues),other_errors=list(other),limitations=list(limitations),reuse_candidates=list(reuse))
    b.write_json(path,reviews)

def first_reviews():
    ordinary={
1:'类方法递归使用裸名称 _get_nonflat_cls，模块导入时 NameError；另有非平坦父类选择逻辑错误。按名称解析与算法错误记录，不因出现递归名称就计项目 API 调用误用。',
3:'没有处理 uncertainty.array 为 None 的合法输入，None ** 2 报错。普通可选值边界遗漏。',
4:'同样没有处理 var_uncert.array=None，调用第三方 NumPy.sqrt 报错；不是项目 API 误调用。',
6:'NumPy helper 返回参数没有包成 (converted,)；还把样本轴加在开头、没有修正负 axis。Distribution 构造接受该 ndarray，失败来自 helper 的返回协议和广播算法；没有把普通数组计算差异计 API 克隆。',
8:'对已具有 samples 字段的结构化 dtype 重复包装，并且错误处理 itemsize/步幅。NumPy dtype 是第三方接口；当前是布局算法错误。',
14:'一维分支只返回 x,y，调用方要求 x,y,None；同时遗漏 AstropyUserWarning 和因变量过滤要求。普通返回协议/功能遗漏。',
15:'不存在 self._match_re，且捕获组 year/day/hour 不匹配项目正则 yr/d/hr；属于名称和解析逻辑错误，所调用正则 match 属于标准库。',
16:'把时间分量进位误写成32位整数截断，60秒不进位；纯数学/边界算法错误。',
17:'输出缺单位和零值省略，精度硬编码9；component_format_only 保留普通浮点相加，只改格式与 self.precision 即使原测试通过（44次目标调用）。two_sum 是复用候选，没有失败因果。',
22:'没有把 LaTeX 列名映射回参数名，导致 from_table 报未使用参数；还遗漏单位启用上下文和 format 验证。没有传不支持的关键字，API 调用本身可用，当前是输入预处理功能遗漏。',
23:'HTML 序列化未清除单位、未把 cosmology 类型写成列，LaTeX 名称算法不匹配 _FORMAT_TABLE；还缺 overwrite 文档。to_format/table.write 接口存在，失败归因于序列化步骤遗漏，不沿用上一轮 unsupported latex_names 参数的误用标签。',
27:'把 Index.deconstruct 的逻辑放到迁移 RenameIndex 类，self.name/fields 等属性不存在。整体功能/接收对象假设错误，未调用项目方法前即失败。',
28:'RenameIndex 并不是操作容器，没有 self.operations；没有实现实际状态重命名。普通功能错误。',
31:'直接修改共享 Index.name，未克隆索引或 reload_model，迁移状态和已缓存模型不一致。没有手工实现复制/模型重载算法，仅遗漏相关动作，不把缺少 clone/reload_model 本身认定为 API 克隆。',
40:'datetime 被模块 imports 绑定为 datetime 类，datetime.timezone.utc 名称层级不符；另有弃用警告文本差异。涉及标准库，排除项目 API 误用。',
44:'未从 Enum 元组值中剥离翻译标签，交给标准库 EnumMeta 后无法构造整数成员；还遗漏重复值检查。普通枚举预处理错误。',
46:'self.settings/self.supported_language_codes 不存在。fallback_names_only 只修配置名称并保留手写分割算法即通过原测试；get_supported_language_variant 虽有复用机会，但当前失败不是重写算法导致，不计克隆。',
48:'把 Index 对象当成字符串进行 % 插值，Python 运算 TypeError；没有尝试克隆对象或正确设置 name。普通对象类型假设错误。',
50:'issubclass(member,cls) 方向反了，且 isinstance(type) 不等同于模型元类；Python 类型逻辑错误，不计项目内 API。',
    }
    for n,note in ordinary.items():
        ident=b.load_tasks()[n-1][1]['instance_id']
        e=json.loads((b.CASES/ident/'batch_execution.json').read_text())
        if e.get('status')=='failure_requires_attribution':record(n,note,other=[note])
    record(7,'从 Distribution.distribution 取得 ndarray 后，又读取其 n_samples。只修正属性接收者为原 Distribution，原测试通过（15次调用）。',[
        issue('api_misuse','Distribution.n_samples / Distribution.distribution','误解 distribution 属性返回的原始样本数组，在错误对象上读取项目 n_samples。','distribution_receiver_only：退出码0，保留其他分支不变。',['n_samples','distribution'],['array.distribution.n_samples'])])
    record(18,'把私有 _CosmologyWrapper 直接传给 Cosmology.from_format；仅解包后相应 columns/len 错误消失。再修正布尔格式和错误消息即通过。',[
        issue('api_misuse','Cosmology.from_format','将内部包装对象当作可注册格式对象交给转换接口。','unwrap_argument_only 消除包装器错误；unwrap_and_validation 原测试通过，303次调用。',['from_format','_CosmologyWrapper'],['Cosmology.from_format'])],other=['format 对 False_/True_、已有 Cosmology 的合法格式及异常类/文案处理错误。'])
    record(19,'手写 Cosmology 转换循环绕过 _parse_formats，未处理 format 关键字、广播和转换禁止规则。只替换解析区域后仅剩两个参数数量消息断言。',[
        issue('api_clone','_parse_formats','手工逐参数转换替代项目统一格式解析。','parse_formats_api_only：格式/转换测试失败消失，只余两个 TypeError 消息文本差异。',['_parse_formats'],['sig.bind_partial','Cosmology.from_format'])],other=['参数数量异常消息带了多余括号，两个文案测试仍失败。'])
    record(20,'两个独立协议错误：等价分支调用 is_equivalent 形成到自身的调用环；严格相等分支却使用 __equiv__。分步修改证实两个失败集合，最后通过。',[
        issue('api_misuse','Cosmology.is_equivalent / __equiv__','在 cosmology_equal 内经 is_equivalent 重入自身，得到错误结果。','equivalence_dispatch_only 修正等价分支后只剩严格相等场景失败。',['is_equivalent','__equiv__'],['c1.is_equivalent']),
        issue('api_misuse','Cosmology.__equiv__ / __eq__','严格相等分支错误调用允许平坦/非平坦等价的协议。','equivalence_and_equality 再将该处改为 c1 == c2，原测试通过（69次调用）。',['__equiv__','__eq__'],['eq = c1.__equiv__'])])
    record(30,'Unnamed index 的反向迁移应为 no-op，生成函数仍调用需要有效旧索引名的正向重命名，抛出 No index named None。',[
        issue('api_misuse','RenameIndex.database_forwards','对没有命名旧索引的反向迁移调用不适用的正向操作。','unnamed_operation_guard 只增加 old_fields 的 no-op 守卫，原测试通过（2次调用）。',['database_forwards'],['self.database_forwards'])])
    record(33,'Count/Avg 的子表达式应通过 get_source_expressions 获取，不能假设有 expressions 属性。只换访问方式即通过。',[
        issue('api_misuse','Expression.get_source_expressions','违反多态表达式的子节点访问协议。','expression_children_api：原3次目标调用所在测试通过。',['get_source_expressions'],['self.expressions'])])
    record(36,'排除不存在 self.index 后，remove_index 继续试图删除已经正向移除的索引。只修动作方向为 add_index 即通过。',[
        issue('api_misuse','SchemaEditor.remove_index / add_index','反向恢复索引时调用删除接口。','restore_index_lookup_only：索引查找正确后仍失败；restore_index_action：保留其余逻辑，改为 add_index(...concurrently=True) 后通过。',['remove_index','add_index'],['schema_editor.remove_index'])],other=['self.index 属性不存在，需要从目标模型状态查找索引。'])
    record(37,'手工构造 DDL Statement 重复父类 _create_index_sql，漏掉模板要求的 condition 参数。先补导入仍 KeyError，再仅替换构造片段为父类 API 后通过。',[
        issue('api_clone','BaseDatabaseSchemaEditor._create_index_sql','手工 DDL 组装遗漏模板替换条件。','index_ddl_imports_only：KeyError condition；parent_index_builder：保留前处理和相同 sql，退出码0，44次调用。',['_create_index_sql'],['return Statement','extra=tablespace_sql'])],other=['原始 Statement/Table 名称没有导入。'])
    record(12,'首先在 NumPy.broadcast_arrays 与 Astropy hook 之间递归；后面的 Distribution(copy=False) 关键字也不受项目构造器支持，但尚未执行到且未局部验证。',[
        issue('api_misuse','Distribution.__new__','copy=False 是项目构造器不支持的关键字，当前被递归屏蔽。','原测试观察到 RecursionError；没有把仅静态可见的后续构造器问题计为 confirmed。',['Distribution'],['copy=False'],status='suspected')],other=['直接在已注册的 helper 内调用同一 NumPy 函数造成递归，且 helper 返回协议错误。'],complete=False)
    record(29,'首先 self.fields 不存在，后面 self.index 也不是 RenameIndex 的属性；手工 remove/add 替代 rename_index 具有复用疑点，但尚未隔离普通状态分支错误。',[
        issue('api_clone','SchemaEditor.rename_index','手工删建索引是否构成失败型克隆尚缺因果验证。','生成原测试首先失败于不存在的 fields；不能因未调用 rename_index 就确认克隆。',['rename_index'],['schema_editor.remove_index','schema_editor.add_index'],status='suspected')],other=['Named/unnamed 索引状态分支与操作属性不符。'],complete=False)
    record(39,'ChoicesType 在该历史版本不存在，回退后把 Choices 枚举当作零参 callable；还有过早求值及深度边界问题。',[
        issue('api_clone','CallableChoiceIterator','手工处理 callable 是否破坏惰性迭代契约需单独验证。','当前失败首先是 EnumType.__call__ 缺 value，尚无独立惰性接口对照。',['CallableChoiceIterator','ChoicesMeta'],['value = value()'],status='suspected')],other=['枚举类别名称错误、None/Promise 和 depth 语义不符。'],complete=False)
    audit.snapshot()

if __name__=='__main__':first_reviews()
