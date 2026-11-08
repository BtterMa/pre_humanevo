import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='field_isomorphism_factor' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/sympy/polys/numberfields/isomorphism.py' and 96<=frame.f_code.co_firstlineno<=124: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3068430da9e4/runs/1792821991979069783_algebraic_number_ext_name/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/numberfields/tests/test_isomorphism.py', 'sympy/polys/numberfields/tests/test_minpoly.py', 'sympy/polys/numberfields/tests/test_numbers.py', 'sympy/utilities/tests/test_lambdify.py', 'sympy/utilities/tests/test_pickling.py'], subprocess=False, verbose=True, kw=['test_field_isomorphism_pslq', 'test_field_isomorphism', 'test_minimal_polynomial', 'test_to_number_field', 'test_AlgebraicNumber', 'test_to_algebraic_integer', 'test_IntervalPrinter', 'test_isolate', 'test_special_printers', 'test_core_numbers'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
