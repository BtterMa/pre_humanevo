import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/batch_source/sympy-4063fa8437fc4319bdbdf1735075a2f9853f4498/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/batch_source/sympy-4063fa8437fc4319bdbdf1735075a2f9853f4498')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/batch_source/sympy-4063fa8437fc4319bdbdf1735075a2f9853f4498/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='register_handlerclass' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/batch_source/sympy-4063fa8437fc4319bdbdf1735075a2f9853f4498/sympy/core/operations.py' and 575<=frame.f_code.co_firstlineno<=582: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f8809aff4d69/runs/1792821850219422928_dispatcher_register_receiver/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_operations.py', 'sympy/core/tests/test_power.py', 'sympy/matrices/expressions/tests/test_matadd.py', 'sympy/matrices/expressions/tests/test_matmul.py', 'sympy/multipledispatch/tests/test_dispatcher.py'], subprocess=False, verbose=True, kw=['test_add_dispatcher', 'test_mul_dispatcher', 'test_power_dispatcher', 'test_evaluate', 'test_sort_key', 'test_matadd_sympify', 'test_matadd_of_matrices', 'test_doit_args', 'test_matrix_Add_with_scalar', 'test_construction_with_mul', 'test_ambiguity_register_error_ignore_dup'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
