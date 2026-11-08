import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/batch_source/sympy-cd86e3c3335a7f43379185c239619c576522ef4a/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/batch_source/sympy-cd86e3c3335a7f43379185c239619c576522ef4a')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/batch_source/sympy-cd86e3c3335a7f43379185c239619c576522ef4a/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='schur_partition' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/batch_source/sympy-cd86e3c3335a7f43379185c239619c576522ef4a/sympy/combinatorics/schur_number.py' and 71<=frame.f_code.co_firstlineno<=127: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/70260742c295/runs/1792820328603547314_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/combinatorics/tests/test_schur_number.py', 'sympy/core/tests/test_args.py'], subprocess=False, verbose=True, kw=['test_schur_partition', 'test_schur_number', 'test_sympy__integrals__rubi__utility_function__rubi_log', 'test_sympy__integrals__rubi__utility_function__Int'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
