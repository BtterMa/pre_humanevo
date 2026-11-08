import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/482d9673cfee/batch_source/django-fcd44b889f36c4be87910745614a0a4c88d7a3d8/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/482d9673cfee/batch_source/django-fcd44b889f36c4be87910745614a0a4c88d7a3d8')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/482d9673cfee/batch_source/django-fcd44b889f36c4be87910745614a0a4c88d7a3d8/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_check_callback' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/482d9673cfee/batch_source/django-fcd44b889f36c4be87910745614a0a4c88d7a3d8/django/urls/resolvers.py' and 365<=frame.f_code.co_firstlineno<=427: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/482d9673cfee/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'check_framework.test_urls.CheckUrlConfigTests.test_check_view_not_class', 'urlpatterns.tests.SimplifiedURLTests.test_invalid_view', 'urlpatterns.tests.SimplifiedURLTests.test_invalid_view_instance', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
