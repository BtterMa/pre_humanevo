import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='pytest_sessionfinish' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_source/pytest-646a46e5f4b1f1ae5a06dcbc91fcdebfc235a28a/src/_pytest/tmpdir.py' and 288<=frame.f_code.co_firstlineno<=305: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/dbae772db290/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'testing/test_tmpdir.py::TestConfigTmpPath::test_policy_failed_removes_only_passed_dir', 'testing/test_tmpdir.py::TestConfigTmpPath::test_policy_failed_removes_basedir_when_all_passed', 'testing/test_tmpdir.py::TestNumberedDir::test_cleanup_keep_0', 'testing/test_tmpdir.py::test_tmp_path_factory_create_directory_with_safe_permissions', 'testing/test_tmpdir.py::test_tmp_path_factory_fixes_up_world_readable_permissions']))
