import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='complete_irradiance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/pvlib/irradiance.py' and 2954<=frame.f_code.co_firstlineno<=2976: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6affdae3b3c1/runs/1792821190728761641_irradiance_cosine_name_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test_clearness_index or test_clearness_index_zenith_independent or test_clearsky_index or test_complete_irradiance or test_gti_dirint or test_kt_kt_prime_factor or test_perez or test_perez_arrays or test_perez_components or test_perez_negative_horizon or test_poa_components', 'pvlib/tests/test_irradiance.py']))
