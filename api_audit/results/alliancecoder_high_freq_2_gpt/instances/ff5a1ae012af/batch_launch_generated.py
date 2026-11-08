import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ff5a1ae012af/batch_source/django-d4fff711d4c97356bd6ba1273d2a5e349326eb5f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ff5a1ae012af/batch_source/django-d4fff711d4c97356bd6ba1273d2a5e349326eb5f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ff5a1ae012af/batch_source/django-d4fff711d4c97356bd6ba1273d2a5e349326eb5f/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='resolve_expression' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ff5a1ae012af/batch_source/django-d4fff711d4c97356bd6ba1273d2a5e349326eb5f/django/db/models/expressions.py' and 563<=frame.f_code.co_firstlineno<=566: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ff5a1ae012af/runs/1792820079269492959_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'aggregation.tests.AggregateTestCase.test_aggregation_subquery_annotation_multivalued', 'check_framework.test_database.DatabaseCheckTests.test_mysql_strict_mode', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
