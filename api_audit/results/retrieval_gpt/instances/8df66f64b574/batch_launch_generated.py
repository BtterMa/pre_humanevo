import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_set_linear_velocity' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_source/sympy-5794faca9bb071c6075cd43bb91fcabcfc67a677/sympy/physics/mechanics/joint.py' and 2157<=frame.f_code.co_firstlineno<=2293: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8df66f64b574/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/mechanics/tests/test_joint.py'], subprocess=False, verbose=True, kw=['test_weld_joint'])
sys.exit(0 if result else 1)
