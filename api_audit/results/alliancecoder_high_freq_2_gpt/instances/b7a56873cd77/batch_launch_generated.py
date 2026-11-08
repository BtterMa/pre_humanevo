import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b7a56873cd77/batch_source/django-78f163a4fb3937aca2e71786fbdd51a0ef39629e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b7a56873cd77/batch_source/django-78f163a4fb3937aca2e71786fbdd51a0ef39629e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b7a56873cd77/batch_source/django-78f163a4fb3937aca2e71786fbdd51a0ef39629e/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_varchar_column' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b7a56873cd77/batch_source/django-78f163a4fb3937aca2e71786fbdd51a0ef39629e/django/db/backends/postgresql/base.py' and 83<=frame.f_code.co_firstlineno<=98: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b7a56873cd77/runs/1792819943922007994_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_docs.test_views.TestFieldType.test_char_fields', 'inspectdb.tests.InspectDBTestCase.test_char_field_unlimited', 'invalid_models_tests.test_ordinary_fields.CharFieldTests.test_missing_max_length', 'postgres_tests.test_array.TestChecks.test_field_checks', 'postgres_tests.test_array.TestChecks.test_nested_field_checks', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
