import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_group_contains' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/src/_pytest/_code/code.py' and 723<=frame.f_code.co_firstlineno<=757: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d4ee9f58e586/runs/1792821205830391288_exception_stringify_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_contains_exception_match or test_contains_exception_match_at_depth_1 or test_contains_exception_match_specific_depth or test_contains_exception_match_unlimited_depth or test_contains_exception_type or test_contains_exception_type_at_depth_1 or test_contains_exception_type_specific_depth or test_contains_exception_type_unlimited_depth or test_doesnt_contain_exception_match or test_doesnt_contain_exception_match_past_depth or test_doesnt_contain_exception_type or test_doesnt_contain_exception_type_past_depth', 'testing/code/test_excinfo.py']))
