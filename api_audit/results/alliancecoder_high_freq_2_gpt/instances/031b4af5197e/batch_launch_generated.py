import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/031b4af5197e/batch_source/django-737542390af27616d93f86cd418e2d7f3e874b27/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/031b4af5197e/batch_source/django-737542390af27616d93f86cd418e2d7f3e874b27')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/031b4af5197e/batch_source/django-737542390af27616d93f86cd418e2d7f3e874b27/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='check_database_version_supported' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/031b4af5197e/batch_source/django-737542390af27616d93f86cd418e2d7f3e874b27/django/db/backends/base/base.py' and 196<=frame.f_code.co_firstlineno<=212: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/031b4af5197e/runs/1792820030445194263_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'backends.base.test_base.DatabaseWrapperTests.test_get_database_version', 'backends.base.test_base.DatabaseWrapperTests.test_check_database_version_supported_with_none_as_database_version', 'backends.base.test_base.MultiDatabaseTests.test_multi_database_init_connection_state_called_once', 'backends.mysql.tests.Tests.test_check_database_version_supported', 'backends.oracle.tests.Tests.test_check_database_version_supported', 'backends.postgresql.tests.Tests.test_get_database_version', 'backends.postgresql.tests.Tests.test_check_database_version_supported', 'backends.sqlite.tests.Tests.test_check_database_version_supported', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
