import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b69759630f8/batch_source/sympy-25216a2153156b0744f1f0169264a0eab59d8d6e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b69759630f8/batch_source/sympy-25216a2153156b0744f1f0169264a0eab59d8d6e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b69759630f8/batch_source/sympy-25216a2153156b0744f1f0169264a0eab59d8d6e/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='matrix_derive' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b69759630f8/batch_source/sympy-25216a2153156b0744f1f0169264a0eab59d8d6e/sympy/tensor/array/expressions/arrayexpr_derivatives.py' and 96<=frame.f_code.co_firstlineno<=106: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b69759630f8/runs/1792820281994943894_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/codegen/tests/test_array_utils.py', 'sympy/core/tests/test_args.py', 'sympy/tensor/array/expressions/tests/test_array_expressions.py', 'sympy/tensor/array/expressions/tests/test_arrayexpr_derivatives.py'], subprocess=False, verbose=True, kw=['test_sympy__tensor__array__expressions__array_expressions__ZeroArray', 'test_arrayexpr_derivatives1'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
