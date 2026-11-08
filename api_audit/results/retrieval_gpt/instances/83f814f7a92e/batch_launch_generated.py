import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_source/sympy-eec3dd610b00970d522a90517d1251f87539167c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_source/sympy-eec3dd610b00970d522a90517d1251f87539167c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_source/sympy-eec3dd610b00970d522a90517d1251f87539167c/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='cse_release_variables' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_source/sympy-eec3dd610b00970d522a90517d1251f87539167c/sympy/simplify/cse_main.py' and 90<=frame.f_code.co_firstlineno<=160: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/83f814f7a92e/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import sympy
result=sympy.test(*['sympy/simplify/tests/test_cse.py', 'sympy/utilities/tests/test_lambdify.py'], subprocess=False, verbose=True, kw=['test_cse_release_variables', 'test_cse_list', 'test_lambdify_cse'])
sys.exit(0 if result else 1)
