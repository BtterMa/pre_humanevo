import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/batch_source/seaborn-c412ddf1fede5d8882a6c230826c1d8fbbf61911/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/batch_source/seaborn-c412ddf1fede5d8882a6c230826c1d8fbbf61911')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/batch_source/seaborn-c412ddf1fede5d8882a6c230826c1d8fbbf61911/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_percentile' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/batch_source/seaborn-c412ddf1fede5d8882a6c230826c1d8fbbf61911/seaborn/_stats/order.py' and 62<=frame.f_code.co_firstlineno<=70: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0a5b046d07f6/runs/1792820192764568486_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_grouped or test_int_k or test_list_k or test_method or test_orientation or test_with_na', 'tests/_stats/test_order.py']))
