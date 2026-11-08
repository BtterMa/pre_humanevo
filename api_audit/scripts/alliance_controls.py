"""Local causal controls for the new generation; old labels are not imported."""
from concurrent.futures import ThreadPoolExecutor, as_completed
import alliance_audit as audit
audit.configure()
from control_cases import run_case
import batch_audit as b

def source(n):
    _,g,t=b.load_tasks()[n-1]
    return g['instance_id'],(b.CASES/g['instance_id']/'generated.py').read_text()

def main():
    cases=[]
    ident,code=source(7)
    cases.append((ident,{'distribution_receiver_only':code.replace('array.distribution.n_samples','array.n_samples')}))
    ident,code=source(10)
    guard=code.replace('    if ncore_out is None:\n        return Distribution(result)', '''    if isinstance(result, Distribution) or not getattr(result, 'shape', ()):
        return result
    if ncore_out is None:
        return Distribution(result)''')
    cases.append((ident,{'distribution_constructor_guard':guard}))
    ident,code=source(17)
    code=code.replace('round(second, 9)','round(second, self.precision)')
    start=code.index('    return [')
    code=code[:start]+'''    comps = [f'{v}{u}' for v,u in zip([day,hour,minute,second], ['d','hr','min','s']) if v != 0]
    return comps or ['0.0s']
'''
    cases.append((ident,{'component_format_only':code}))
    ident,code=source(18)
    unwrapped=code.replace('    if isinstance(cosmo, Cosmology):','    if isinstance(cosmo, _CosmologyWrapper):\n        cosmo = cosmo.wrapped\n    if isinstance(cosmo, Cosmology):',1)
    validated=unwrapped.replace('        if format in (True, None):','        if format in _COSMO_AOK:')
    start=validated.index('        raise TypeError(');end=validated.index('\n\n    if format is False:',start)
    validated=validated[:start]+'''        allowed = '/'.join(map(str, _COSMO_AOK))
        raise ValueError(f"for parsing a Cosmology, 'format' must be {allowed}, not {format}")'''+validated[end:]
    validated=validated.replace('if format is False:', 'if format == False_:').replace('if format is True:', 'if format == True_:')
    start=validated.index('        raise TypeError(');end=validated.index('\n\n    if format == True_:',start)
    validated=validated[:start]+'''        raise TypeError(f"if 'format' is False, arguments must be a Cosmology, not {cosmo}")'''+validated[end:]
    cases.append((ident,{'unwrap_argument_only':unwrapped,'unwrap_and_validation':validated}))
    ident,code=source(19)
    start=code.index('        ba = sig.bind_partial(');end=code.index('\n    return wrapper',start)
    code=code[:start]+'''        fmt = kwargs.pop('format', False)
        parsed = _parse_formats(*args, format=fmt)
        return pyfunc(*parsed, **kwargs)
'''+code[end:]
    cases.append((ident,{'parse_formats_api_only':code}))
    ident,code=source(20)
    equivalent=code.replace('        return bool(c1.is_equivalent(c2))', '''        eq = c1.__equiv__(c2)
        if eq is NotImplemented:
            eq = c2.__equiv__(c1)
        return False if eq is NotImplemented else bool(eq)''')
    strict=equivalent.replace('    eq = c1.__equiv__(c2)\n    if eq is NotImplemented:', '    eq = c1 == c2\n    if eq is NotImplemented:')
    cases.append((ident,{'equivalence_dispatch_only':equivalent,'equivalence_and_equality':strict}))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case,*case) for case in cases]):future.result()

if __name__=='__main__':main()
