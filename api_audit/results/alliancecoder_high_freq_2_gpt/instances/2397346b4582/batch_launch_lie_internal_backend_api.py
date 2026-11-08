import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/batch_source/sympy-319769964c4f3fa3839b90f5764709736717e2cd/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/batch_source/sympy-319769964c4f3fa3839b90f5764709736717e2cd')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/batch_source/sympy-319769964c4f3fa3839b90f5764709736717e2cd/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_general_solution' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/batch_source/sympy-319769964c4f3fa3839b90f5764709736717e2cd/sympy/solvers/ode/single.py' and 2878<=frame.f_code.co_firstlineno<=2934: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2397346b4582/runs/1792822430694105048_lie_internal_backend_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/solvers/ode/tests/test_lie_group.py'], subprocess=False, verbose=True, kw=['test_user_infinitesimals'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
