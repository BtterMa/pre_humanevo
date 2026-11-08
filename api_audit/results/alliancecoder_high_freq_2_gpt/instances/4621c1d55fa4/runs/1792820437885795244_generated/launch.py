import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/batch_source/sympy-2a4ce49fb5cc81c4529584318f008bf5b1652640/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/batch_source/sympy-2a4ce49fb5cc81c4529584318f008bf5b1652640')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/batch_source/sympy-2a4ce49fb5cc81c4529584318f008bf5b1652640/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='excenters' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/batch_source/sympy-2a4ce49fb5cc81c4529584318f008bf5b1652640/sympy/geometry/polygon.py' and 2617<=frame.f_code.co_firstlineno<=2629: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4621c1d55fa4/runs/1792820437885795244_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/geometry/tests/test_polygon.py'], subprocess=False, verbose=True, kw=['test_polygon'], slow=True)
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
