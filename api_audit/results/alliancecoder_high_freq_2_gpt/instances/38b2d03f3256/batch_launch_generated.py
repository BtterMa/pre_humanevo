import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/38b2d03f3256/batch_source/sympy-2b70f3f1f69abcc97971e0f9668dba09f24c81bd/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/38b2d03f3256/batch_source/sympy-2b70f3f1f69abcc97971e0f9668dba09f24c81bd')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/38b2d03f3256/batch_source/sympy-2b70f3f1f69abcc97971e0f9668dba09f24c81bd/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='bit_scan1' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/38b2d03f3256/batch_source/sympy-2b70f3f1f69abcc97971e0f9668dba09f24c81bd/sympy/external/ntheory.py' and 17<=frame.f_code.co_firstlineno<=25: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/38b2d03f3256/runs/1792820301627114257_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/external/tests/test_ntheory.py', 'sympy/ntheory/tests/test_factor_.py'], subprocess=False, verbose=True, kw=['test_bit_scan1', 'test_bit_scan0'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
