"""Explicit local-edit experiments for reviewed failure candidates."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
from batch_audit import ROOT, CASES, WORKSPACE, launch, write_json


def run_case(ident, variants, selected=None):
    out = CASES / ident
    meta = json.loads((out / 'batch_meta.json').read_text())
    if selected:
        meta['test_files'] = list(dict.fromkeys(p for p, q in selected))
        meta['selected_tests'] = selected
    result = {}
    for stage, code in variants.items():
        if code is not None:
            (out / (stage + '.py')).write_text(code)
        result[stage] = launch(meta, stage, timeout=120)
    dest = out / 'controls.json'
    previous = json.loads(dest.read_text()) if dest.exists() else {}
    previous.update(result)
    write_json(dest, previous)
    print(ident, {k: (v['returncode'], v['target_calls']) for k, v in result.items()}, flush=True)


def main():
    def gen(ident):
        return (CASES / ident / 'generated.py').read_text()
    cases = []
    ident = '02d20bbd7e39'
    cases.append((ident, {'gold': None, 'generated': None},
                  [('tests/migrations/test_executor.py', ['ExecutorTests', 'test_run'])]))
    ident = '05ada863a4cf'
    cases.append((ident, {'gold': None, 'generated': None},
                  [('sympy/utilities/tests/test_lambdify.py', ['test_numpy_logical_ops'])]))
    ident = '0e17daca5f3e'
    copy_only = 'def _format_names_with_class(self, cls, objs):\n    return [obj.clone() for obj in objs]\n'
    cases.append((ident, {'copy_api_only': copy_only}, None))
    ident = '16dc368a89b4'
    guard = '''    if self.connector in {Combinable.MUL, Combinable.DIV}:
        try:
            lhs_type = self.lhs.output_field.get_internal_type()
            rhs_type = self.rhs.output_field.get_internal_type()
        except (AttributeError, FieldError):
            pass
        else:
            allowed_fields = {'DecimalField', 'DurationField', 'FloatField', 'IntegerField'}
            if lhs_type not in allowed_fields or rhs_type not in allowed_fields:
                raise DatabaseError(f'Invalid arguments for operator {self.connector}.')
'''
    code = gen(ident)
    start = code.index('    if self.output_field')
    end = code.index('    return sql, params', start)
    cases.append((ident, {'operand_type_guard': code[:start] + guard + code[end:]}, None))
    ident = '1da51b8d8ff9'
    code = gen(ident).replace('self.admin_site.get_model_admin_model(app_label, model_name)', 'apps.get_model(app_label, model_name)')
    cases.append((ident, {'model_lookup_api_only': code}, None))
    ident = '284de502c984'
    code = gen(ident)
    start = code.index('    M = H\n')
    end = code.index('    S = smith_normal_form', start)
    cases.append((ident, {'matrix_argument_only': code[:start] + '    M = H.matrix.to_Matrix()\n\n' + code[end:]}, None))
    ident = '3e1e967e9b79'
    code = gen(ident).replace('    self.register_lookup(lookup, lookup_name)', '''    if lookup_name is None:
        lookup_name = lookup.lookup_name
    if "instance_lookups" not in self.__dict__:
        self.instance_lookups = {}
    self.instance_lookups[lookup_name] = lookup''')
    cases.append((ident, {'instance_registry_only': code}, None))
    ident = '41e521adf8ae'
    code = gen(ident).replace('    return PrimeIdeal(ZK, p, I)', '''    m, n = I.matrix.shape
    residue_degree = m - n
    generators = ZK.matrix * I.matrix
    gens = [ZK.parent(generators[:, j], denom=ZK.denom) for j in range(generators.shape[1])]
    alpha = _two_elt_rep(gens, ZK, p, f=residue_degree)
    return PrimeIdeal(ZK, p, alpha, residue_degree)''')
    cases.append((ident, {'prime_ideal_arguments_only': code}, None))
    ident = '44c8031cb036'
    code = gen(ident).replace('        except Http404:\n            pass',
                            '        except Http404 as exc:\n            return await sync_to_async(response_for_exception)(request, exc)')
    cases.append((ident, {'exception_response_only': code}, None))
    with ThreadPoolExecutor(max_workers=3) as executor:
        for future in as_completed([executor.submit(run_case, *case) for case in cases]):
            future.result()


if __name__ == '__main__':
    main()
