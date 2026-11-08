import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_print_And' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/sympy/printing/numpy.py' and 468<=frame.f_code.co_firstlineno<=470: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/05ada863a4cf/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['bin/test_optional_dependencies.py', 'sympy/printing/tests/test_jax.py', 'sympy/printing/tests/test_numpy.py', 'sympy/testing/runtests.py', 'sympy/utilities/tests/test_lambdify.py'], subprocess=False, verbose=True, kw=[])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
