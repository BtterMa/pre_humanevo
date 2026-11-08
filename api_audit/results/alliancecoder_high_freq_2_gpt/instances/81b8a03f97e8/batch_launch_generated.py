import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/81b8a03f97e8/batch_source/django-9a07999aef7958c9b5441e368cd90646d0edc5c9/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/81b8a03f97e8/batch_source/django-9a07999aef7958c9b5441e368cd90646d0edc5c9')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/81b8a03f97e8/batch_source/django-9a07999aef7958c9b5441e368cd90646d0edc5c9/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='asend_robust' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/81b8a03f97e8/batch_source/django-9a07999aef7958c9b5441e368cd90646d0edc5c9/django/dispatch/dispatcher.py' and 332<=frame.f_code.co_firstlineno<=379: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/81b8a03f97e8/runs/1792820054165491892_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'postgres_tests.test_apps.PostgresConfigTests.test_register_type_handlers_connection', 'signals.tests.AsyncReceiversTests.test_asend', 'signals.tests.AsyncReceiversTests.test_send', 'signals.tests.AsyncReceiversTests.test_send_robust', 'signals.tests.AsyncReceiversTests.test_asend_robust', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
