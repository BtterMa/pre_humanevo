import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6d824abba4a/batch_source/django-7132d17de1399345a38858c20221850bdef43d0e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6d824abba4a/batch_source/django-7132d17de1399345a38858c20221850bdef43d0e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6d824abba4a/batch_source/django-7132d17de1399345a38858c20221850bdef43d0e/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='timezone_constructor' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6d824abba4a/batch_source/django-7132d17de1399345a38858c20221850bdef43d0e/django/templatetags/tz.py' and 22<=frame.f_code.co_firstlineno<=32: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/d6d824abba4a/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_views.tests', 'admin_widgets.tests', 'datetimes.tests', 'db_functions.datetime.test_extract_trunc', 'migrations.test_writer', 'settings_tests.tests', 'timezones.tests', 'utils_tests.test_autoreload', 'utils_tests.test_timezone', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
