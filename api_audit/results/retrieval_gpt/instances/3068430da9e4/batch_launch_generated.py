import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='field_isomorphism_factor' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3068430da9e4/batch_source/sympy-4028a7f59d16afa9d9e2f55c465d040ceeec06bf/sympy/polys/numberfields/isomorphism.py' and 96<=frame.f_code.co_firstlineno<=133: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3068430da9e4/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/numberfields/tests/test_isomorphism.py', 'sympy/polys/numberfields/tests/test_minpoly.py', 'sympy/polys/numberfields/tests/test_numbers.py', 'sympy/utilities/tests/test_lambdify.py', 'sympy/utilities/tests/test_pickling.py'], subprocess=False, verbose=True, kw=['test_field_isomorphism_pslq', 'test_field_isomorphism', 'test_minimal_polynomial', 'test_to_number_field', 'test_AlgebraicNumber', 'test_to_algebraic_integer', 'test_IntervalPrinter', 'test_isolate', 'test_special_printers', 'test_core_numbers'])
sys.exit(0 if result else 1)
