import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/batch_source/pvlib-python-0.8/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/batch_source/pvlib-python-0.8')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/batch_source/pvlib-python-0.8/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_prep_inputs_albedo' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/batch_source/pvlib-python-0.8/pvlib/modelchain.py' and 1346<=frame.f_code.co_firstlineno<=1352: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/922c7954216c/runs/1792821201599456504_albedo_default_fallback/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test_Array_get_irradiance or test_PVSystem_get_irradiance or test_PVSystem_get_irradiance_albedo or test_PVSystem_get_irradiance_model or test_PVSystem_multi_array_get_irradiance or test_PVSystem_multi_array_get_irradiance_multi_irrad or test_bird or test_get_ground_diffuse_albedo_0 or test_get_ground_diffuse_albedo_series or test_get_ground_diffuse_albedo_surface or test_get_ground_diffuse_simple_float or test_get_ground_diffuse_simple_series or test_get_irradiance or test_get_total_irradiance_albedo or test_gti_dirint or test_prepare_inputs_albedo_in_weather or test_prepare_inputs_multi_weather', 'pvlib/tests/test_clearsky.py', 'pvlib/tests/test_irradiance.py', 'pvlib/tests/test_modelchain.py', 'pvlib/tests/test_pvsystem.py', 'pvlib/tests/test_tracking.py']))
