import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/batch_source/sympy-68a011f75ec8a2c2edb2f3ee7de2349af0b0d567/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/batch_source/sympy-68a011f75ec8a2c2edb2f3ee7de2349af0b0d567')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/batch_source/sympy-68a011f75ec8a2c2edb2f3ee7de2349af0b0d567/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='apply_load' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/batch_source/sympy-68a011f75ec8a2c2edb2f3ee7de2349af0b0d567/sympy/physics/continuum_mechanics/cable.py' and 249<=frame.f_code.co_firstlineno<=294: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/36790ecd55c2/runs/1792820431814851271_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/continuum_mechanics/tests/test_cable.py'], subprocess=False, verbose=True, kw=['test_cable'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
