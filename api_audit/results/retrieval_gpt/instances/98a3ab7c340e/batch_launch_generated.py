import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98a3ab7c340e/batch_source/django-599f3e2cda50ab084915ffd08edb5ad6cad61415/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98a3ab7c340e/batch_source/django-599f3e2cda50ab084915ffd08edb5ad6cad61415')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98a3ab7c340e/batch_source/django-599f3e2cda50ab084915ffd08edb5ad6cad61415/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_alter_column_database_default_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98a3ab7c340e/batch_source/django-599f3e2cda50ab084915ffd08edb5ad6cad61415/django/db/backends/base/schema.py' and 1313<=frame.f_code.co_firstlineno<=1349: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/98a3ab7c340e/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'basic.tests', 'field_defaults.tests', 'invalid_models_tests.test_ordinary_fields', 'migrations.test_autodetector', 'migrations.test_base', 'migrations.test_operations', 'schema.tests', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
