import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_calc_delta' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/pvlib/irradiance.py' and 1225<=frame.f_code.co_firstlineno<=1234: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6566230e3a3c/runs/1792821196744463818_airmass_boundary_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test_get_total_irradiance or test_perez_driesse or test_perez_driesse_airmass or test_perez_driesse_arrays or test_perez_driesse_components or test_perez_driesse_scalar', 'pvlib/tests/test_irradiance.py']))
