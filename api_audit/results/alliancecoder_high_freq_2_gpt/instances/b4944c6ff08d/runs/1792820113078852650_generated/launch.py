import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4944c6ff08d/batch_source/django-069bee7c1232458a0f13c2e30daa8df99dbd3680/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4944c6ff08d/batch_source/django-069bee7c1232458a0f13c2e30daa8df99dbd3680')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4944c6ff08d/batch_source/django-069bee7c1232458a0f13c2e30daa8df99dbd3680/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='conditional_expression_supported_in_where_clause' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4944c6ff08d/batch_source/django-069bee7c1232458a0f13c2e30daa8df99dbd3680/django/db/backends/oracle/operations.py' and 613<=frame.f_code.co_firstlineno<=617: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4944c6ff08d/runs/1792820113078852650_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'expressions.tests.BasicExpressionsTests.test_filtering_on_q_that_is_boolean', 'expressions.tests.BasicExpressionsTests.test_exists_in_filter', 'expressions.tests.BasicExpressionsTests.test_subquery_in_filter', 'expressions.tests.BasicExpressionsTests.test_case_in_filter_if_boolean_output_field', 'expressions.tests.BasicExpressionsTests.test_boolean_expression_combined', 'expressions_case.tests.CaseWhenTests.test_invalid_when_constructor_args', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
