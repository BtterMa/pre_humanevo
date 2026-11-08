import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_set_linear_velocity' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/sympy/physics/mechanics/joint.py' and 2157<=frame.f_code.co_firstlineno<=2170: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8df66f64b574/runs/1792820396079507482_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/mechanics/tests/test_joint.py'], subprocess=False, verbose=True, kw=['test_weld_joint'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
