import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='fdiff' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/batch_source/sympy-d5d8c1428494774f4b80847c89db21c6bc3bc748/sympy/physics/_biomechanics/characteristic.py' and 580<=frame.f_code.co_firstlineno<=586: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5a39cadd1b00/runs/1792820377549955154_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_class or test_derivative_print_code or test_differentiate_wrt_c0 or test_differentiate_wrt_c1 or test_differentiate_wrt_c2 or test_differentiate_wrt_c3 or test_differentiate_wrt_fl_T or test_differentiate_wrt_l_M_tilde or test_differentiate_wrt_l_T_tilde or test_doit or test_doit_evaluate_false or test_expression_print_latex or test_function_print_latex or test_instance or test_inverse or test_lambdify or test_lambdify_jax or test_lambdify_numpy or test_print_code or test_sympy__physics___biomechanics__characteristic__CharacteristicCurveFunction or test_sympy__physics___biomechanics__characteristic__FiberForceLengthPassiveDeGroote2016 or test_sympy__physics___biomechanics__characteristic__TendonForceLengthDeGroote2016 or test_sympy__physics___biomechanics__characteristic__TendonForceLengthInverseDeGroote2016 or test_with_default_constants', 'sympy/core/tests/test_args.py', 'sympy/physics/_biomechanics/tests/test_characteristic.py']))
