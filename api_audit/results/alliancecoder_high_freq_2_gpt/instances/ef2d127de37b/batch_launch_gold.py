import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ef2d127de37b/batch_source/astropy-2f29cfdaadfbf76cf0193e06e332de66f6675b8e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ef2d127de37b/batch_source/astropy-2f29cfdaadfbf76cf0193e06e332de66f6675b8e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ef2d127de37b/batch_source/astropy-2f29cfdaadfbf76cf0193e06e332de66f6675b8e/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='outer' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ef2d127de37b/batch_source/astropy-2f29cfdaadfbf76cf0193e06e332de66f6675b8e/astropy/units/quantity_helper/function_helpers.py' and 1171<=frame.f_code.co_firstlineno<=1176: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ef2d127de37b/runs/1792819904063075087_gold/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_astype or test_linalg_cross or test_linalg_outer or test_linalg_tensordot or test_matmul or test_svdvals or test_unique_all or test_unique_counts or test_unique_inverse or test_unique_values', 'astropy/units/tests/test_quantity_non_ufuncs.py', 'astropy/utils/masked/tests/test_function_helpers.py']))
