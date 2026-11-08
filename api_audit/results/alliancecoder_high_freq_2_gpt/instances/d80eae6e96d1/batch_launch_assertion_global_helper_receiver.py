import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='visit_NamedExpr' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/src/_pytest/assertion/rewrite.py' and 949<=frame.f_code.co_firstlineno<=956: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d80eae6e96d1/runs/1792821208468103072_assertion_global_helper_receiver/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_assertion_inline_walrus_operator or test_assertion_inline_walrus_operator_reverse or test_assertion_walrus_no_variable_name_conflict or test_assertion_walrus_operator or test_assertion_walrus_operator_boolean_composite or test_assertion_walrus_operator_boolean_none_fails or test_assertion_walrus_operator_compare_boolean_fails or test_assertion_walrus_operator_dont_rewrite or test_assertion_walrus_operator_fail_assertion or test_assertion_walrus_operator_true_assertion_and_changes_variable_value or test_assertion_walrus_operator_value_changes_cleared_after_each_test', 'testing/test_assertrewrite.py']))
