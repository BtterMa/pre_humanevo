import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/batch_source/sympy-fe44a9396123e7fbfa1401da5e9384ca073272be/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/batch_source/sympy-fe44a9396123e7fbfa1401da5e9384ca073272be')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/batch_source/sympy-fe44a9396123e7fbfa1401da5e9384ca073272be/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='fdiff' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/batch_source/sympy-fe44a9396123e7fbfa1401da5e9384ca073272be/sympy/codegen/numpy_nodes.py' and 22<=frame.f_code.co_firstlineno<=25: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cba28b89eb85/runs/1792820260951807057_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/codegen/tests/test_numpy_nodes.py', 'sympy/codegen/tests/test_rewriting.py', 'sympy/core/tests/test_args.py', 'sympy/printing/tests/test_numpy.py'], subprocess=False, verbose=True, kw=['test_logaddexp', 'test_logaddexp_opt', 'test_sympy__codegen__numpy_nodes__logaddexp', 'test_numpy_logaddexp'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
