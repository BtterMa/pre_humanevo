import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73475cb40a56/batch_source/django-b181cae2e3697b2e53b5b67ac67e59f3b05a6f0d/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73475cb40a56/batch_source/django-b181cae2e3697b2e53b5b67ac67e59f3b05a6f0d')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73475cb40a56/batch_source/django-b181cae2e3697b2e53b5b67ac67e59f3b05a6f0d/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='to_wsgi_name' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73475cb40a56/batch_source/django-b181cae2e3697b2e53b5b67ac67e59f3b05a6f0d/django/http/request.py' and 464<=frame.f_code.co_firstlineno<=469: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73475cb40a56/runs/1792820010704457675_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'i18n.tests.UnprefixedDefaultLanguageTests.test_unprefixed_language_with_accept_language', 'i18n.tests.UnprefixedDefaultLanguageTests.test_unprefixed_language_with_non_valid_language', 'test_client.tests.RequestFactoryTest.test_request_factory_default_headers', 'test_client.tests.RequestFactoryTest.test_request_factory_sets_headers', 'test_client.tests.AsyncRequestFactoryTest.test_request_factory_sets_headers', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
