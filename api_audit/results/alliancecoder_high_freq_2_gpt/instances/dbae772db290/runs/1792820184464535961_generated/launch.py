import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='pytest_sessionfinish' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/src/_pytest/tmpdir.py' and 288<=frame.f_code.co_firstlineno<=308: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/dbae772db290/runs/1792820184464535961_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_cleanup_keep_0 or test_policy_failed_removes_basedir_when_all_passed or test_policy_failed_removes_only_passed_dir or test_tmp_path_factory_create_directory_with_safe_permissions or test_tmp_path_factory_fixes_up_world_readable_permissions', 'testing/test_tmpdir.py']))
