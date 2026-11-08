import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3fdba35f04dc/batch_source/astropy-e2a2ca3eab1defc71aedf4cf3982f7d4793faacf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3fdba35f04dc/batch_source/astropy-e2a2ca3eab1defc71aedf4cf3982f7d4793faacf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3fdba35f04dc/batch_source/astropy-e2a2ca3eab1defc71aedf4cf3982f7d4793faacf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__or__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3fdba35f04dc/batch_source/astropy-e2a2ca3eab1defc71aedf4cf3982f7d4793faacf/astropy/table/table.py' and 2245<=frame.f_code.co_firstlineno<=2252: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3fdba35f04dc/runs/1792819915690098739_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_merge_operator or test_update_operator', 'astropy/table/tests/test_table.py']))
