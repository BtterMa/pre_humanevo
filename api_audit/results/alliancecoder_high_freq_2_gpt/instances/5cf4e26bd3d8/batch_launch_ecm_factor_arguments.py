import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/batch_source/sympy-61469dab5e6d864c4f5ad4735067ab86428e66ca/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/batch_source/sympy-61469dab5e6d864c4f5ad4735067ab86428e66ca')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/batch_source/sympy-61469dab5e6d864c4f5ad4735067ab86428e66ca/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='ecm' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/batch_source/sympy-61469dab5e6d864c4f5ad4735067ab86428e66ca/sympy/ntheory/ecm.py' and 274<=frame.f_code.co_firstlineno<=321: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5cf4e26bd3d8/runs/1792821852186114653_ecm_factor_arguments/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/ntheory/tests/test_ecm.py'], subprocess=False, verbose=True, kw=['test_ecm'], slow=True)
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
