import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3d914f9348c9/batch_source/django-83c803f161044fbfbfcd9a0c94ca93dc131be662/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3d914f9348c9/batch_source/django-83c803f161044fbfbfcd9a0c94ca93dc131be662')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3d914f9348c9/batch_source/django-83c803f161044fbfbfcd9a0c94ca93dc131be662/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__getattr__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3d914f9348c9/batch_source/django-83c803f161044fbfbfcd9a0c94ca93dc131be662/django/utils/timezone.py' and 44<=frame.f_code.co_firstlineno<=56: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3d914f9348c9/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'migrations.test_writer.WriterTests.test_serialize_datetime', 'timezones.tests.UTCAliasTests.test_alias_deprecation_warning', 'timezones.tests.UTCAliasTests.test_timezone_module_dir_includes_utc', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
