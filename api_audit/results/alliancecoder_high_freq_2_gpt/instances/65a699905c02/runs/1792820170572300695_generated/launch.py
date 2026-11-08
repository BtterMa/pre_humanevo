import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='schlick_diffuse' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/pvlib/iam.py' and 807<=frame.f_code.co_firstlineno<=835: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/65a699905c02/runs/1792820170572300695_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', '-p', 'requests_mock.contrib._pytest_plugin', '-k', 'test_schlick or test_schlick_diffuse', 'pvlib/tests/test_iam.py']))
