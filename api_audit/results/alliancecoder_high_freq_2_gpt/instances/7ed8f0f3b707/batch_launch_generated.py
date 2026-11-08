import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/batch_source/sympy-d59a18d14483d70d6e968529d1aa9e72f4ef5a52/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/batch_source/sympy-d59a18d14483d70d6e968529d1aa9e72f4ef5a52')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/batch_source/sympy-d59a18d14483d70d6e968529d1aa9e72f4ef5a52/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_set_lame_coefficient_mapping' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/batch_source/sympy-d59a18d14483d70d6e968529d1aa9e72f4ef5a52/sympy/vector/coordsysrect.py' and 179<=frame.f_code.co_firstlineno<=188: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7ed8f0f3b707/runs/1792820213444091034_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/vector/tests/test_coordsysrect.py'], subprocess=False, verbose=True, kw=['test_lame_coefficients'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
