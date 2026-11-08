import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/batch_source/sympy-da4929882a0492492549f8dd5a67f262df1ff142/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/batch_source/sympy-da4929882a0492492549f8dd5a67f262df1ff142')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/batch_source/sympy-da4929882a0492492549f8dd5a67f262df1ff142/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_hprint_Pow' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/batch_source/sympy-da4929882a0492492549f8dd5a67f262df1ff142/sympy/printing/pycode.py' and 382<=frame.f_code.co_firstlineno<=401: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c17edaae86e4/runs/1792821987407862853_power_module_format_call/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/codegen/tests/test_pyutils.py', 'sympy/printing/tests/test_lambdarepr.py', 'sympy/printing/tests/test_pycode.py', 'sympy/utilities/tests/test_lambdify.py'], subprocess=False, verbose=True, kw=['test_standard', 'test_sqrt', 'test_PythonCodePrinter', 'test_PythonCodePrinter_standard', 'test_NumPyPrinter', 'test_special_printers'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
