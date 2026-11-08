import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/batch_source/sympy-68022011872a20c27abd047125e5feb8ce3289cc/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/batch_source/sympy-68022011872a20c27abd047125e5feb8ce3289cc')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/batch_source/sympy-68022011872a20c27abd047125e5feb8ce3289cc/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='linear_programming' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/batch_source/sympy-68022011872a20c27abd047125e5feb8ce3289cc/sympy/solvers/inequalities.py' and 1103<=frame.f_code.co_firstlineno<=1204: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7559ca4a957c/runs/1792821843721887399_simplex_output_lists_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/solvers/tests/test_inequalities.py'], subprocess=False, verbose=True, kw=['test_linear_programming'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
