import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/batch_source/pytest-398783521383e7f0d9897da679e8c12061024f30/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/batch_source/pytest-398783521383e7f0d9897da679e8c12061024f30')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/batch_source/pytest-398783521383e7f0d9897da679e8c12061024f30/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_resolve_msg_to_reason' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/batch_source/pytest-398783521383e7f0d9897da679e8c12061024f30/src/_pytest/outcomes.py' and 200<=frame.f_code.co_firstlineno<=211: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8d27ba37c5d8/runs/1792821206022285920_warning_and_usage_apis/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_exit_with_msg_and_reason_fails or test_exit_with_msg_is_deprecated or test_exit_with_reason_works_ok or test_fail_fails_with_msg_and_reason or test_fail_using_reason_works_ok or test_fail_with_msg_is_deprecated or test_skip_fails_with_msg_and_reason or test_skip_using_reason_works_ok or test_skip_with_msg_is_deprecated or test_wrap_session_exit_sessionfinish', 'testing/deprecated_test.py', 'testing/test_main.py', 'testing/test_skipping.py']))
