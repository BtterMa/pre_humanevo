import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_source/django-f3f9d03edf17ccfa17263c7efa0b1350d1ac9278/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_source/django-f3f9d03edf17ccfa17263c7efa0b1350d1ac9278')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_source/django-f3f9d03edf17ccfa17263c7efa0b1350d1ac9278/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_qualify_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/batch_source/django-f3f9d03edf17ccfa17263c7efa0b1350d1ac9278/django/db/models/sql/compiler.py' and 590<=frame.f_code.co_firstlineno<=641: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c837649cce43/runs/1792807931259852348_inner_compiler_with_import/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'expressions_window.tests.WindowFunctionTests.test_filter', 'expressions_window.tests.WindowFunctionTests.test_filter_conditional_annotation', 'expressions_window.tests.WindowFunctionTests.test_filter_conditional_expression', 'expressions_window.tests.WindowFunctionTests.test_filter_column_ref_rhs', 'expressions_window.tests.WindowFunctionTests.test_filter_values', 'expressions_window.tests.WindowFunctionTests.test_filter_alias', 'expressions_window.tests.WindowFunctionTests.test_filter_select_related', 'expressions_window.tests.WindowFunctionTests.test_exclude', 'expressions_window.tests.WindowFunctionTests.test_heterogeneous_filter', 'expressions_window.tests.WindowFunctionTests.test_limited_filter', 'expressions_window.tests.WindowFunctionTests.test_filter_count', 'expressions_window.tests.WindowFunctionTests.test_distinct_window_function', 'expressions_window.tests.NonQueryWindowTests.test_invalid_filter', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
