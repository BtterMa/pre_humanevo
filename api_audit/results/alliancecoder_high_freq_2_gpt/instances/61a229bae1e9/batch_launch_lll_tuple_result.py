import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/batch_source/sympy-72c0253bda01ee8f04c5766e3e71351902564413/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/batch_source/sympy-72c0253bda01ee8f04c5766e3e71351902564413')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/batch_source/sympy-72c0253bda01ee8f04c5766e3e71351902564413/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='lll_transform' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/batch_source/sympy-72c0253bda01ee8f04c5766e3e71351902564413/sympy/matrices/repmatrix.py' and 430<=frame.f_code.co_firstlineno<=433: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/61a229bae1e9/runs/1792821828261497120_lll_tuple_result/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/matrices/tests/test_repmatrix.py'], subprocess=False, verbose=True, kw=['test_lll'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
