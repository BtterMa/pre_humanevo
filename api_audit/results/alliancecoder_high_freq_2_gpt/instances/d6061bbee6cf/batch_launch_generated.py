import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6061bbee6cf/batch_source/sympy-9c238528db39f8d3501e447ad22561372fdda2be/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6061bbee6cf/batch_source/sympy-9c238528db39f8d3501e447ad22561372fdda2be')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6061bbee6cf/batch_source/sympy-9c238528db39f8d3501e447ad22561372fdda2be/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_recursive_to_string' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6061bbee6cf/batch_source/sympy-9c238528db39f8d3501e447ad22561372fdda2be/sympy/utilities/lambdify.py' and 941<=frame.f_code.co_firstlineno<=962: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6061bbee6cf/runs/1792820303410103928_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/codegen/tests/test_pynodes.py', 'sympy/codegen/tests/test_rewriting.py', 'sympy/core/tests/test_args.py', 'sympy/printing/tests/test_c.py', 'sympy/printing/tests/test_fortran.py', 'sympy/printing/tests/test_pycode.py', 'sympy/utilities/tests/test_lambdify.py'], subprocess=False, verbose=True, kw=['test_List', 'test_create_expand_pow_optimization', 'test_sympy__codegen__pynodes__List', 'test_ccode_UnevaluatedExpr', 'test_ccode_array_like_containers', 'test_UnevaluatedExpr', 'test_PythonCodePrinter', 'test_own_module'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
