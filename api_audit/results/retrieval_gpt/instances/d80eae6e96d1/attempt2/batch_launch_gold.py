import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='visit_NamedExpr' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_source/pytest-d5dda84ef346b83e0b634a92e00c62a8a10e0061/src/_pytest/assertion/rewrite.py' and 949<=frame.f_code.co_firstlineno<=959: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d80eae6e96d1/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_dont_rewrite', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_inline_walrus_operator', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_inline_walrus_operator_reverse', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_no_variable_name_conflict', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_true_assertion_and_changes_variable_value', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_fail_assertion', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_boolean_composite', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_compare_boolean_fails', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_boolean_none_fails', 'testing/test_assertrewrite.py::TestIssue10743::test_assertion_walrus_operator_value_changes_cleared_after_each_test']))
