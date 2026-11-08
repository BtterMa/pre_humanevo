"""Additional isolated API-contract experiments, retaining each intermediate."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from batch_audit import ROOT, CASES, WORKSPACE, load_tasks
from control_cases import run_case

def main():
    tasks = load_tasks()
    cases = []
    def source(n):
        ident = tasks[n-1][1]['instance_id']
        return ident, (CASES/ident/'generated.py').read_text()
    ident, code = source(21)
    code = code.replace('self.admin_site.get_model_admin_model(app_label, model_name)', 'apps.get_model(app_label, model_name)')
    start, end = code.index('    if to_field_name:'), code.index('    target_model =')
    code = code[:start] + code[end:]
    code = code.replace('    return term,', '''    to_field_name = getattr(source_field.remote_field, 'field_name', model_admin.model._meta.pk.name)
    if not model_admin.to_field_allowed(request, to_field_name):
        raise PermissionDenied
    return term,''')
    code = code.replace('raise Http404("No search_fields configured.")', "raise Http404('%s must have search_fields for the autocomplete_view.' % type(model_admin).__qualname__)")
    cases.append((ident, {'lookup_and_validation':code}))
    ident, code = source(79)
    receiver = code.replace('self.to_dfm_or_ddm()', 'self._rep.convert_to(ZZ).rep.to_dfm_or_ddm()')
    result = receiver.replace('return reduced.to_sdm(), transform.to_sdm()', 'return self._fromrep(DomainMatrix.from_rep(reduced)), self._fromrep(DomainMatrix.from_rep(transform))')
    # Keep the original delta to distinguish receiver/result wrapping from arithmetic.
    cases.append((ident, {'lll_receiver_only':receiver, 'lll_receiver_and_results':result}))
    ident, code = source(88)
    start, end = code.index('        if hasattr(g, "to_matrix"):'), code.index('        if hasattr(col, "shape"):')
    coords = code[:start] + '        col = g.col.to_Matrix()\n\n' + code[end:]
    matrix = coords.replace('    H = hermite_normal_form(M,', '    M = DomainMatrix.from_Matrix(M).convert_to(ZZ)\n    H = hermite_normal_form(M,')
    cases.append((ident, {'generator_coordinates_only':coords, 'coordinates_and_hnf_type':matrix}))
    ident, code = source(69)
    argument = code.replace('        latex_names=latex_names,\n', '')
    columns = argument.replace('    return from_table(', '''    if latex_names:
        for name, latex in _FORMAT_TABLE.items():
            if latex in table.colnames:
                table.rename_column(latex, name)
    return from_table(''')
    validated = columns.replace('    kwargs["format"] = "ascii.html"', '''    fmt = kwargs.pop("format", "ascii.html")
    if fmt != "ascii.html":
        raise ValueError(f"format must be 'ascii.html', not {fmt}")
    kwargs["format"] = "ascii.html"''')
    cases.append((ident, {'reader_argument_only':argument, 'reader_argument_and_columns':columns, 'reader_validation':validated}))
    ident, code = source(161)
    argument = code.replace(', latex_names=latex_names)', ')')
    options = argument.replace('cosmology_in_meta=True', 'cosmology_in_meta=False')
    formatting = '''    cosmo_cls = type(cosmology)
    for name, col in table.columns.items():
        param = getattr(cosmo_cls, name, None)
        if isinstance(param, Parameter) and param.unit not in (None, u.one):
            table.replace_column(name, (col << param.unit).value, copy=False)
    if latex_names:
        table.rename_columns(cosmology.__parameters__, [_FORMAT_TABLE.get(k, k) for k in cosmology.__parameters__])
'''
    options = options.replace('    kwargs["format"]', formatting + '    kwargs["format"]')
    options = options.replace('raise ValueError(\'format must be "ascii.html"\')', '''raise ValueError(f"format must be 'ascii.html', not {kwargs['format']}")''')
    cases.append((ident, {'writer_argument_only':argument, 'writer_serialization_options':options}))
    ident, code = source(129)
    # Independently retain missing-column behavior before replacing the extraction.
    output = code.replace("self.albedo = weather['albedo']", "self.results.albedo = weather['albedo']")
    helper = output.replace("    if 'albedo' not in weather:\n        raise KeyError(\"'albedo' key not found in weather dictionary.\")\n\n    self.results.albedo = weather['albedo']", "    self.results.albedo = _tuple_from_dfs(weather, 'albedo')")
    fallback = helper.replace("    self.results.albedo = _tuple_from_dfs(weather, 'albedo')", "    try:\n        self.results.albedo = _tuple_from_dfs(weather, 'albedo')\n    except KeyError:\n        self.results.albedo = tuple(a.albedo for a in self.system.arrays)")
    cases.append((ident, {'albedo_output_only':output, 'albedo_extraction_api':helper, 'albedo_and_fallback':fallback}))
    ident, code = source(172)
    enum = code.replace('    if callable(value):', '''    from django.db.models.enums import ChoicesMeta
    if isinstance(value, ChoicesMeta):
        return value.choices
    if callable(value):''',1)
    lazy = enum.replace('    if callable(value):\n        return normalize_choices(value(), depth=depth + 1)', '''    if callable(value):
        if depth == 0:
            from django.utils.choices import CallableChoiceIterator
            return CallableChoiceIterator(value)
        return normalize_choices(value(), depth=depth + 1)''')
    cases.append((ident, {'choices_enum_dispatch':enum, 'choices_lazy_api':lazy}))
    # Recreate the supplemental migration test with immutable launch/log paths.
    ident, code = source(2)
    cases.append((ident, {'gold':None, 'generated':None}, [('tests/migrations/test_executor.py', ['ExecutorTests','test_run'])]))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case, *case) for case in cases]):
            future.result()

if __name__ == '__main__':
    main()
