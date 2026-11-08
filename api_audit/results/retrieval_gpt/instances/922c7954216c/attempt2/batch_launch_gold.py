import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_source/pvlib-python-3f397ed44075b01f4ba535750356859195a51b2d/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_source/pvlib-python-3f397ed44075b01f4ba535750356859195a51b2d')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_source/pvlib-python-3f397ed44075b01f4ba535750356859195a51b2d/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_prep_inputs_albedo' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_source/pvlib-python-3f397ed44075b01f4ba535750356859195a51b2d/pvlib/modelchain.py' and 1346<=frame.f_code.co_firstlineno<=1355: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/922c7954216c/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_clearsky.py::test_bird', 'pvlib/tests/test_irradiance.py::test_get_ground_diffuse_simple_float', 'pvlib/tests/test_irradiance.py::test_get_ground_diffuse_simple_series', 'pvlib/tests/test_irradiance.py::test_get_ground_diffuse_albedo_0', 'pvlib/tests/test_irradiance.py::test_get_ground_diffuse_albedo_series', 'pvlib/tests/test_irradiance.py::test_get_ground_diffuse_albedo_surface', 'pvlib/tests/test_irradiance.py::test_get_total_irradiance_albedo', 'pvlib/tests/test_irradiance.py::test_gti_dirint', 'pvlib/tests/test_modelchain.py::test_prepare_inputs_multi_weather', 'pvlib/tests/test_modelchain.py::test_prepare_inputs_albedo_in_weather', 'pvlib/tests/test_pvsystem.py::test_PVSystem_get_irradiance', 'pvlib/tests/test_pvsystem.py::test_PVSystem_get_irradiance_albedo', 'pvlib/tests/test_pvsystem.py::test_PVSystem_get_irradiance_model', 'pvlib/tests/test_pvsystem.py::test_PVSystem_multi_array_get_irradiance', 'pvlib/tests/test_pvsystem.py::test_PVSystem_multi_array_get_irradiance_multi_irrad', 'pvlib/tests/test_pvsystem.py::test_Array_get_irradiance', 'pvlib/tests/test_tracking.py::test_get_irradiance']))
