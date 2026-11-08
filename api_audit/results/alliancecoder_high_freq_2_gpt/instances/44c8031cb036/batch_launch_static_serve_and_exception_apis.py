import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/batch_source/django-4652f1f0aa459a7b980441d629648707c32e36bf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/batch_source/django-4652f1f0aa459a7b980441d629648707c32e36bf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/batch_source/django-4652f1f0aa459a7b980441d629648707c32e36bf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_response_async' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/batch_source/django-4652f1f0aa459a7b980441d629648707c32e36bf/django/contrib/staticfiles/handlers.py' and 57<=frame.f_code.co_firstlineno<=62: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/44c8031cb036/runs/1792820757867783658_static_serve_and_exception_apis/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'asgi.tests.ASGITest.test_static_file_response', 'staticfiles_tests.test_handlers.TestASGIStaticFilesHandler.test_get_async_response', 'staticfiles_tests.test_handlers.TestASGIStaticFilesHandler.test_get_async_response_not_found', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
