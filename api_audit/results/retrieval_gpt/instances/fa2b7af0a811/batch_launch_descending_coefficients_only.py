import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_source/sympy-8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_source/sympy-8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_source/sympy-8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='dup_bernoulli' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_source/sympy-8e65a427a9cd0d0c54f1afaf16ad8c0f4c3f539a/sympy/polys/appellseqs.py' and 30<=frame.f_code.co_firstlineno<=53: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/fa2b7af0a811/batch_descending_coefficients_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/tests/test_appellseqs.py'], subprocess=False, verbose=True, kw=['test_bernoulli_poly', 'test_bernoulli_c_poly', 'test_genocchi_poly', 'test_euler_poly', 'test_andre_poly'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
