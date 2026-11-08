import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/batch_source/django-004f985b918d5ea36fbed9b050459dd22edaf396/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/batch_source/django-004f985b918d5ea36fbed9b050459dd22edaf396')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/batch_source/django-004f985b918d5ea36fbed9b050459dd22edaf396/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_fallback_language' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/batch_source/django-004f985b918d5ea36fbed9b050459dd22edaf396/django/middleware/locale.py' and 19<=frame.f_code.co_firstlineno<=31: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/31489056e091/runs/1792820223199980346_fallback_language_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'i18n.tests.UnprefixedDefaultLanguageTests.test_unprefixed_language_with_accept_language', 'i18n.tests.UnprefixedDefaultLanguageTests.test_unprefixed_language_with_cookie_language', 'i18n.tests.UnprefixedDefaultLanguageTests.test_unprefixed_language_with_non_valid_language', 'i18n.tests.CountrySpecificLanguageTests.test_get_language_from_request_null', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
