import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='faiman_rad' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/pvlib/temperature.py' and 469<=frame.f_code.co_firstlineno<=495: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a665a4592042/runs/1792820170563329719_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test_faiman_default or test_faiman_kwargs or test_faiman_list or test_faiman_ndarray or test_faiman_rad_ir or test_faiman_rad_no_ir', 'pvlib/tests/test_temperature.py']))
