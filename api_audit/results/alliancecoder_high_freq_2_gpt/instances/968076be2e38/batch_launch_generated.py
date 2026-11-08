import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/968076be2e38/batch_source/sympy-94fb720696f5f5d12bad8bc813699fd696afd2fb/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/968076be2e38/batch_source/sympy-94fb720696f5f5d12bad8bc813699fd696afd2fb')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/968076be2e38/batch_source/sympy-94fb720696f5f5d12bad8bc813699fd696afd2fb/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='companion' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/968076be2e38/batch_source/sympy-94fb720696f5f5d12bad8bc813699fd696afd2fb/sympy/matrices/common.py' and 1110<=frame.f_code.co_firstlineno<=1135: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/968076be2e38/runs/1792820390171201585_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/matrices/expressions/tests/test_companion.py', 'sympy/matrices/tests/test_commonmatrix.py'], subprocess=False, verbose=True, kw=['test_sympy__matrices__expressions__companion__CompanionMatrix', 'test_creation', 'test_shape', 'test_entry', 'test_as_explicit', 'test_companion'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
