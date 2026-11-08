import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/batch_source/sympy-9104980668755d0611af1de37d06e8401a0e2f98/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/batch_source/sympy-9104980668755d0611af1de37d06e8401a0e2f98')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/batch_source/sympy-9104980668755d0611af1de37d06e8401a0e2f98/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='regular_point' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/batch_source/sympy-9104980668755d0611af1de37d06e8401a0e2f98/sympy/vector/implicitregion.py' and 70<=frame.f_code.co_firstlineno<=91: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2811745d7b8d/runs/1792821827201761239_implicit_region_expression/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/vector/tests/test_implicitregion.py'], subprocess=False, verbose=True, kw=['test_sympy__vector__vector__VectorMul', 'test_ImplicitRegion', 'test_regular_point', 'test_singular_points_and_multiplicty', 'test_rational_parametrization'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
