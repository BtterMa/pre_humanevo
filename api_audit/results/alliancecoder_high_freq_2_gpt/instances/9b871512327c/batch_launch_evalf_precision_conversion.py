import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/batch_source/sympy-65e7294640461f305921fa36a57b5bdc1ff85eeb/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/batch_source/sympy-65e7294640461f305921fa36a57b5bdc1ff85eeb')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/batch_source/sympy-65e7294640461f305921fa36a57b5bdc1ff85eeb/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_eval_evalf' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/batch_source/sympy-65e7294640461f305921fa36a57b5bdc1ff85eeb/sympy/physics/vector/dyadic.py' and 532<=frame.f_code.co_firstlineno<=539: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9b871512327c/runs/1792821908345998750_evalf_precision_conversion/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/vector/tests/test_dyadic.py', 'sympy/physics/vector/tests/test_vector.py'], subprocess=False, verbose=True, kw=['test_dyadic_evalf', 'test_vector_evalf'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
