from concurrent.futures import ThreadPoolExecutor, as_completed
from alliance_controls import source, run_case, b

def main():
    cases=[]
    ident,code=source(9)
    helper='''    if function in FUNCTION_HELPERS:
        try:
            parsed_args, parsed_kwargs, out = FUNCTION_HELPERS[function](*args, **kwargs)
        except NotImplementedError:
            return self._not_implemented_or_raise(function, types)
        result = super().__array_function__(function, types, parsed_args, parsed_kwargs)
        return result if result is NotImplemented else self._result_as_distribution(result, out=out)
'''
    pos=code.index('    if not all(')
    cases.append((ident,{'registered_helper_branch':code[:pos]+helper+code[pos:]}))
    ident,code=source(10)
    code=(b.CASES/ident/'distribution_constructor_guard.py').read_text()
    start=code.index('    if axis is None:');end=code.index('\n    return Distribution(result)',start)
    code=code[:start]+'''    result = np.moveaxis(result, normalize_axis_index(axis, result.ndim) - ncore_out, -1)
'''+code[end:]
    cases.append((ident,{'constructor_and_axis':code}))
    ident,code=source(30)
    cases.append((ident,{'unnamed_operation_guard':code.replace('    # Swap index names', '    if self.old_fields:\n        return\n    # Swap index names',1)}))
    ident,code=source(33)
    cases.append((ident,{'expression_children_api':code.replace('self.expressions','self.get_source_expressions()')}))
    ident,code=source(36)
    lookup="to_state.models[app_label, self.model_name_lower].get_index_by_name(self.name)"
    names=code.replace('self.index',lookup)
    action=names.replace('schema_editor.remove_index(from_model, '+lookup+')','schema_editor.add_index(from_model, '+lookup+', concurrently=True)')
    cases.append((ident,{'restore_index_lookup_only':names,'restore_index_action':action}))
    ident,code=source(37)
    imports=code.replace('    fields = list(fields)','    from django.db.backends.ddl_references import Statement, Table\n    fields = list(fields)')
    start=imports.index('    return Statement(')
    parent=imports[:start]+'''    return super()._create_index_sql(model, fields, name=name, suffix=suffix, using=using, db_tablespace=db_tablespace, col_suffixes=col_suffixes, sql=sql, opclasses=opclasses, condition=condition)
'''
    cases.append((ident,{'index_ddl_imports_only':imports,'parent_index_builder':parent}))
    ident,code=source(46)
    namespace=code.replace('self.settings.LANGUAGE_CODE','settings.LANGUAGE_CODE').replace('self.supported_language_codes','dict(settings.LANGUAGES)')
    start=namespace.index('    if fallback in')
    helper=namespace[:start]+'''    try:
        return translation.get_supported_language_variant(fallback)
    except LookupError:
        return fallback
'''
    cases.append((ident,{'fallback_names_only':namespace,'fallback_language_api':helper}))
    ident,code=source(47)
    argument=code.replace('generated_sql(self, field)','generated_sql(self.connection)')
    wrapper=argument.replace('        return generated_sql(self.connection)', '''        expression_sql, params = generated_sql(self.connection)
        if params:
            expression_sql = expression_sql % tuple(self.quote_value(p) for p in params)
        persistency = 'STORED' if field.db_persist else 'VIRTUAL'
        return f'GENERATED ALWAYS AS ({expression_sql}) {persistency}' ''')
    cases.append((ident,{'generated_sql_argument':argument,'generated_sql_and_wrapper':wrapper}))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case,*case) for case in cases]):future.result()

if __name__=='__main__':main()
