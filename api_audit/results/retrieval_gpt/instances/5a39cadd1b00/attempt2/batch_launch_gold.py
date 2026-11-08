import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='fdiff' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/sympy/physics/_biomechanics/characteristic.py' and 580<=frame.f_code.co_firstlineno<=606: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5a39cadd1b00/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/physics/_biomechanics/tests/test_characteristic.py'], subprocess=False, verbose=True, kw=['test_sympy__physics___biomechanics__characteristic__CharacteristicCurveFunction', 'test_sympy__physics___biomechanics__characteristic__TendonForceLengthDeGroote2016', 'test_sympy__physics___biomechanics__characteristic__TendonForceLengthInverseDeGroote2016', 'test_sympy__physics___biomechanics__characteristic__FiberForceLengthPassiveDeGroote2016', 'test_class', 'test_instance', 'test_doit', 'test_doit_evaluate_false', 'test_with_default_constants', 'test_differentiate_wrt_l_T_tilde', 'test_differentiate_wrt_c0', 'test_differentiate_wrt_c1', 'test_differentiate_wrt_c2', 'test_differentiate_wrt_c3', 'test_inverse', 'test_function_print_latex', 'test_expression_print_latex', 'test_print_code', 'test_derivative_print_code', 'test_lambdify', 'test_lambdify_numpy', 'test_lambdify_jax', 'test_differentiate_wrt_fl_T', 'test_differentiate_wrt_l_M_tilde'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
