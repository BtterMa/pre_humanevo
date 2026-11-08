import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/batch_source/sympy-a2beda4187ec0d1cbfda74a7bc1d090e86375d87/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/batch_source/sympy-a2beda4187ec0d1cbfda74a7bc1d090e86375d87')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/batch_source/sympy-a2beda4187ec0d1cbfda74a7bc1d090e86375d87/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_print_FunctionMatrix' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/batch_source/sympy-a2beda4187ec0d1cbfda74a7bc1d090e86375d87/sympy/printing/pycode.py' and 669<=frame.f_code.co_firstlineno<=672: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8bcbb4c131df/runs/1792820351539314234_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/printing/tests/test_pycode.py'], subprocess=False, verbose=True, kw=['test_NumPyPrinter'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
