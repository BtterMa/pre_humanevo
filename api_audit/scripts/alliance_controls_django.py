from concurrent.futures import ThreadPoolExecutor, as_completed
from alliance_controls import source, run_case, b

def main():
    cases=[]
    ident,code=source(51)
    fields=code.replace('self.quote_name(lhs_field)','self.quote_name(lhs_field.column)').replace('self.quote_name(rhs_field)','self.quote_name(rhs_field.column)')
    types=fields.replace('self._get_column_type(lhs_table, lhs_field)','lhs_field.db_type(self.connection)').replace('self._get_column_type(rhs_table, rhs_field)','rhs_field.db_type(self.connection)')
    cases.append((ident,{'join_field_names_only':fields,'join_types_api':types}))
    ident,code=source(54)
    code=code.replace('    return self.as_sql(self.query.get_compiler(connection=self.connection), self.connection)', '''    inner = self.query.clone()
    inner.subquery = True
    parts = [part for part in [self.where, self.having] if part]
    inner.where = self.query.where.__class__(parts)
    compiler = inner.get_compiler(self.using, elide_empty=self.elide_empty)
    return compiler.as_sql(with_limits=False, with_col_aliases=True)''')
    cases.append((ident,{'qualify_inner_compiler':code}))
    ident,code=source(59)
    receiver=code.replace('self._generator()','self.__iter__()')
    imported=receiver.replace('    chunk_size =','    import asyncio\n    chunk_size =',1)
    cases.append((ident,{'iterator_receiver_only':receiver,'iterator_and_asyncio_import':imported}))
    ident,code=source(61)
    start=code.index('    name =')
    code=code[:start]+'''    def create_name(*args, **kwargs):
        value = self._create_index_name(*args, **kwargs)
        return self.quote_name(value) if quote else value
    return IndexName(table, columns, '_uniq', create_name)
'''
    cases.append((ident,{'indexname_constructor_contract':code}))
    ident,code=source(62)
    source_expr=code.replace('for expr in self.get_source_expressions():','for expr, operator in self.expressions:')
    resolved=source_expr.replace('        if expr is None:', '''        if isinstance(expr, str):
            expr = F(expr)
        expr = expr.resolve_expression(query=query, simple_col=True) if isinstance(expr, F) else expr.resolve_expression(query=query)
        if expr is None:''')
    with_operator=resolved.replace('sqls.append(sql)',"sqls.append('%s WITH %s' % (sql, operator))")
    cases.append((ident,{'constraint_expression_source':source_expr,'constraint_expression_resolution':resolved,'constraint_expression_operator':with_operator}))
    ident,code=source(70)
    replace_args=code.replace("Replace(self.rhs, '-', '')", "Replace(self.rhs, Value('-'), Value(''), output_field=CharField())")
    start=replace_args.index('        if self.rhs_is_direct_value():');end=replace_args.index('    rhs, params =',start)
    direct=replace_args[:start]+'''        if self.rhs_is_direct_value():
            self.rhs = Value(self.rhs)
        self.rhs = Replace(self.rhs, Value('-'), Value(''), output_field=CharField())
'''+replace_args[end:]
    cases.append((ident,{'uuid_replace_arguments':replace_args,'uuid_direct_and_expression':direct}))
    ident,code=source(73)
    syntax=code.rstrip().removesuffix('}')+'\n'
    timestamp=syntax.replace('self._timestamp()','get_migration_name_timestamp()')
    cases.append((ident,{'migration_syntax_only':syntax,'migration_timestamp_api':timestamp}))
    ident,code=source(74)
    query=code.replace('    compiler = self.query.get_compiler', '    query = Query(model=field.model)\n    compiler = query.get_compiler')
    cases.append((ident,{'default_query_receiver':query}))
    ident,code=source(77)
    cases.append((ident,{'default_sentinel_name_only':code.replace('models.NOT_PROVIDED','NOT_PROVIDED')}))
    ident,code=source(79)
    line='        self.restricted_objects[model] = self.restricted_objects[model].difference(qs)'
    code=code.replace(line,'''        objects = set(qs.filter(pk__in=[obj.pk for values in self.restricted_objects[model].values() for obj in values]))
        self.clear_restricted_objects_from_set(model, objects)''')
    cases.append((ident,{'restricted_objects_api':code}))
    ident,code=source(80)
    serve=code.replace('await self.serve_async(request)','await sync_to_async(self.serve)(request)')
    error=serve.replace('await self.get_response_for_exception_async(request, exc)','await sync_to_async(response_for_exception)(request, exc)')
    cases.append((ident,{'static_serve_api_only':serve,'static_serve_and_exception_apis':error}))
    ident,code=source(82)
    imported=code.replace('    against =','    from django.core.exceptions import FieldError\n    against =',1)
    guarded=imported.replace('    try:\n','    if self.condition is None:\n        return\n    try:\n',1)
    cases.append((ident,{'constraint_error_import_only':imported,'constraint_condition_guard':guarded}))
    ident,code=source(87)
    body='''    lhs = self if self.query.can_filter() else self.model._base_manager.filter(pk__in=self.values('pk'))
    rhs = other if other.query.can_filter() else other.model._base_manager.filter(pk__in=other.values('pk'))
    lhs, rhs = lhs.order_by(), rhs.order_by()
    return lhs.difference(rhs).union(rhs.difference(lhs))
'''
    normalized=code[:code.index('    return self.difference')]+body
    guarded=normalized.replace('    lhs =',"    self._check_operator_queryset(other, '^')\n    lhs =",1)
    cases.append((ident,{'xor_setop_preconditions':normalized,'xor_and_operand_guard':guarded}))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case,*case) for case in cases]):future.result()

if __name__=='__main__':main()
