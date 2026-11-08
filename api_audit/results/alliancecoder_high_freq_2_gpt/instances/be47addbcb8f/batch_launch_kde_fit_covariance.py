import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_support' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/seaborn/_stats/density.py' and 122<=frame.f_code.co_firstlineno<=149: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/be47addbcb8f/runs/1792821210093543496_kde_fit_covariance/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_bw_adjust or test_bw_method_scalar or test_columns or test_common_bins_warning or test_common_grid or test_common_input_checks or test_common_norm or test_common_norm_variables or test_common_norm_warning or test_cumulative or test_cumulative_requires_scipy or test_cut or test_gridsize or test_missing or test_singular', 'tests/_stats/test_counting.py', 'tests/_stats/test_density.py']))
