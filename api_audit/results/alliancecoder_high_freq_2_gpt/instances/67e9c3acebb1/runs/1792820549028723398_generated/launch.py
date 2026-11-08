import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/batch_source/sympy-ee255925dca1ac582644b8c88ebfcf89ef9bcf1f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/batch_source/sympy-ee255925dca1ac582644b8c88ebfcf89ef9bcf1f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/batch_source/sympy-ee255925dca1ac582644b8c88ebfcf89ef9bcf1f/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_primitive_root_prime_power_iter' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/batch_source/sympy-ee255925dca1ac582644b8c88ebfcf89ef9bcf1f/sympy/ntheory/residue_ntheory.py' and 122<=frame.f_code.co_firstlineno<=140: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/67e9c3acebb1/runs/1792820549028723398_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/ntheory/tests/test_residue.py'], subprocess=False, verbose=True, kw=['test_residue'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
