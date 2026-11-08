import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/batch_source/sympy-20358ad1d00438592b54451ddd372fd715e29733/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/batch_source/sympy-20358ad1d00438592b54451ddd372fd715e29733')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/batch_source/sympy-20358ad1d00438592b54451ddd372fd715e29733/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__divmod__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/batch_source/sympy-20358ad1d00438592b54451ddd372fd715e29733/sympy/polys/domains/gaussiandomains.py' and 117<=frame.f_code.co_firstlineno<=146: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/43974ed74066/runs/1792821846825648622_gaussian_member_names/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/domains/tests/test_domains.py'], subprocess=False, verbose=True, kw=['test_gaussian_domains'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
