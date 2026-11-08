import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d86580a57f7b/batch_source/sympy-a0ba8dac64d5d58b9a81ac3d5df2dbea487d48c1/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d86580a57f7b/batch_source/sympy-a0ba8dac64d5d58b9a81ac3d5df2dbea487d48c1')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d86580a57f7b/batch_source/sympy-a0ba8dac64d5d58b9a81ac3d5df2dbea487d48c1/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_apply_attr' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d86580a57f7b/batch_source/sympy-a0ba8dac64d5d58b9a81ac3d5df2dbea487d48c1/sympy/equation/sideproxy.py' and 82<=frame.f_code.co_firstlineno<=88: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d86580a57f7b/runs/1792820416644419515_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['bin/test_submodule_imports.py', 'sympy/core/tests/test_args.py', 'sympy/core/tests/test_basic.py', 'sympy/equation/tests/test_equation.py', 'sympy/printing/pretty/tests/test_pretty.py', 'sympy/printing/tests/test_latex.py', 'sympy/printing/tests/test_str.py'], subprocess=False, verbose=True, kw=['test_sympy__equation__equation__SymbolicRelation', 'test_sympy__equation__equation__Equation', 'test_subs_with_Eqn', 'test_Eqn', 'test_SymbolicRelation', 'test_Relational'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
