import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/batch_source/sympy-4b940337dad8cc133a088192a06238fa3a235dff/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/batch_source/sympy-4b940337dad8cc133a088192a06238fa3a235dff')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/batch_source/sympy-4b940337dad8cc133a088192a06238fa3a235dff/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='pole_zero_numerical_data' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/batch_source/sympy-4b940337dad8cc133a088192a06238fa3a235dff/sympy/physics/control/control_plots.py' and 46<=frame.f_code.co_firstlineno<=108: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bfa7634640c5/runs/1792820285582981897_gold/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/control/tests/test_control_plots.py'], subprocess=False, verbose=True, kw=['test_errors', 'test_pole_zero', 'test_bode', 'test_bode_data', 'test_impulse_response', 'test_step_response', 'test_ramp_response'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
