import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_martin_ruiz_to_physical' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/batch_source/pvlib-python-ae848177c7cafae78e4a28a7f9871c29ac484f92/pvlib/iam.py' and 1028<=frame.f_code.co_firstlineno<=1075: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbb1ded63bc7/runs/1792820176134765355_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test__residual_zero_outside_range or test_convert or test_convert__minimize_fails or test_convert_ashrae_physical_no_fix_n or test_convert_custom_weight_func or test_convert_model_not_implemented or test_convert_recover or test_convert_reverse_order_in_physical or test_convert_wrong_model_parameters or test_convert_xtol or test_fit or test_fit__minimize_fails or test_fit_custom_weight_func or test_fit_model_not_implemented or test_marion_diffuse_kwargs or test_marion_diffuse_model', 'pvlib/tests/conftest.py', 'pvlib/tests/test_iam.py']))
