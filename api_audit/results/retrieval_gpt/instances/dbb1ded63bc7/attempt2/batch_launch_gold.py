import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_martin_ruiz_to_physical' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/pvlib/iam.py' and 1028<=frame.f_code.co_firstlineno<=1052: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbb1ded63bc7/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_iam.py::test_marion_diffuse_model', 'pvlib/tests/test_iam.py::test_marion_diffuse_kwargs', 'pvlib/tests/test_iam.py::test_convert', 'pvlib/tests/test_iam.py::test_convert_recover', 'pvlib/tests/test_iam.py::test_convert_ashrae_physical_no_fix_n', 'pvlib/tests/test_iam.py::test_convert_reverse_order_in_physical', 'pvlib/tests/test_iam.py::test_convert_xtol', 'pvlib/tests/test_iam.py::test_convert_custom_weight_func', 'pvlib/tests/test_iam.py::test_convert_model_not_implemented', 'pvlib/tests/test_iam.py::test_convert_wrong_model_parameters', 'pvlib/tests/test_iam.py::test_convert__minimize_fails', 'pvlib/tests/test_iam.py::test_fit', 'pvlib/tests/test_iam.py::test_fit_custom_weight_func', 'pvlib/tests/test_iam.py::test_fit_model_not_implemented', 'pvlib/tests/test_iam.py::test_fit__minimize_fails', 'pvlib/tests/test_iam.py::test__residual_zero_outside_range']))
