import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d48ff4b2f68a/batch_source/sympy-6504644e3ef70f5c30fe5f7e502eb4f209f6be3c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d48ff4b2f68a/batch_source/sympy-6504644e3ef70f5c30fe5f7e502eb4f209f6be3c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d48ff4b2f68a/batch_source/sympy-6504644e3ef70f5c30fe5f7e502eb4f209f6be3c/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_full_implications_lines' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d48ff4b2f68a/batch_source/sympy-6504644e3ef70f5c30fe5f7e502eb4f209f6be3c/sympy/core/facts.py' and 493<=frame.f_code.co_firstlineno<=499: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d48ff4b2f68a/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_assumptions.py'], subprocess=False, verbose=True, kw=['test_pre_generated_assumption_rules_are_valid'])
sys.exit(0 if result else 1)
