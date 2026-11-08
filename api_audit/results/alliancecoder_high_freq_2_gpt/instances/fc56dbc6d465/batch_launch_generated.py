import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fc56dbc6d465/batch_source/sympy-822906143dee2c7951835697c463cb40115bf63e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fc56dbc6d465/batch_source/sympy-822906143dee2c7951835697c463cb40115bf63e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fc56dbc6d465/batch_source/sympy-822906143dee2c7951835697c463cb40115bf63e/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='vector_integrate' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fc56dbc6d465/batch_source/sympy-822906143dee2c7951835697c463cb40115bf63e/sympy/vector/integrals.py' and 138<=frame.f_code.co_firstlineno<=149: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/fc56dbc6d465/runs/1792820392366709377_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/vector/tests/test_integrals.py'], subprocess=False, verbose=True, kw=['test_sympy__vector__integrals__ParametricIntegral', 'test_lineintegrals', 'test_surfaceintegrals', 'test_volumeintegrals'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
