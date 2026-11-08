import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/batch_source/sympy-c80194d7a9bdace718a40147af6e2b5e45630d59/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/batch_source/sympy-c80194d7a9bdace718a40147af6e2b5e45630d59')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/batch_source/sympy-c80194d7a9bdace718a40147af6e2b5e45630d59/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__truediv__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/batch_source/sympy-c80194d7a9bdace718a40147af6e2b5e45630d59/sympy/polys/matrices/domainmatrix.py' and 792<=frame.f_code.co_firstlineno<=796: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a512db2741cd/runs/1792821811896723006_division_nonrecursive_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/matrices/tests/test_domainmatrix.py', 'sympy/polys/matrices/tests/test_domainscalar.py'], subprocess=False, verbose=True, kw=['test_DomainMatrix_scalarmul', 'test_DomainMatrix_truediv', 'test_DomainScalar___new__', 'test_DomainScalar_new', 'test_DomainScalar_repr', 'test_DomainScalar_from_sympy', 'test_DomainScalar_to_domain', 'test_DomainScalar_convert_to', 'test_DomainScalar_unify', 'test_DomainScalar_add', 'test_DomainScalar_sub', 'test_DomainScalar_mul', 'test_DomainScalar_floordiv', 'test_DomainScalar_mod', 'test_DomainScalar_divmod', 'test_DomainScalar_pow', 'test_DomainScalar_pos', 'test_DomainScalar_eq', 'test_DomainScalar_isZero', 'test_DomainScalar_isOne'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
