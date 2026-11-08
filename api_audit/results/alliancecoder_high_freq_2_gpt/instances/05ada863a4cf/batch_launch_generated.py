import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_print_And' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/05ada863a4cf/batch_source/sympy-7871a97e1509bf20d42d2b5d43aa2d7e83acd6fe/sympy/printing/numpy.py' and 468<=frame.f_code.co_firstlineno<=470: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/05ada863a4cf/runs/1792820201055403713_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['bin/test_optional_dependencies.py', 'sympy/printing/tests/test_jax.py', 'sympy/printing/tests/test_numpy.py', 'sympy/testing/runtests.py', 'sympy/utilities/tests/test_lambdify.py'], subprocess=False, verbose=True, kw=['test_jax_piecewise_regression', 'test_jax_logaddexp', 'test_jax_sum', 'test_jax_multiple_sums', 'test_jax_codegen_einsum', 'test_jax_codegen_extra', 'test_jax_relational', 'test_jax_mod', 'test_jax_pow', 'test_jax_expm1', 'test_jax_log1p', 'test_jax_hypot', 'test_jax_log10', 'test_jax_exp2', 'test_jax_log2', 'test_jax_Sqrt', 'test_jax_sqrt', 'test_jax_matsolve', 'test_16857', 'test_issue_17006', 'test_jax_array', 'test_jax_known_funcs_consts', 'test_jax_print_methods', 'test_expm1', 'test_log1p', 'test_hypot', 'test_log10', 'test_exp2', 'test_log2', 'test_Sqrt', 'test_sqrt', 'test_jax_array_arg', 'test_jax_array_arg_using_numpy', 'test_jax_dotproduct'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
