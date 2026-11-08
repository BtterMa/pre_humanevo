import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_group_contains' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_source/pytest-6c2feb75d2c4bb01aa145f8b85f7fb09fe4133cf/src/_pytest/_code/code.py' and 723<=frame.f_code.co_firstlineno<=751: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d4ee9f58e586/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_type', 'testing/code/test_excinfo.py::TestGroupContains::test_doesnt_contain_exception_type', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_match', 'testing/code/test_excinfo.py::TestGroupContains::test_doesnt_contain_exception_match', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_type_unlimited_depth', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_type_at_depth_1', 'testing/code/test_excinfo.py::TestGroupContains::test_doesnt_contain_exception_type_past_depth', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_type_specific_depth', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_match_unlimited_depth', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_match_at_depth_1', 'testing/code/test_excinfo.py::TestGroupContains::test_doesnt_contain_exception_match_past_depth', 'testing/code/test_excinfo.py::TestGroupContains::test_contains_exception_match_specific_depth']))
