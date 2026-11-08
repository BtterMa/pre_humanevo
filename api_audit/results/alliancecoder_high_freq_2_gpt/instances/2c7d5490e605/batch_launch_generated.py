import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='formatTime' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/src/_pytest/logging.py' and 66<=frame.f_code.co_firstlineno<=73: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2c7d5490e605/runs/1792820186402648148_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_date_format_log or test_date_format_percentf_log or test_date_format_percentf_tz_log or test_without_date_format_log', 'testing/logging/test_reporting.py']))
