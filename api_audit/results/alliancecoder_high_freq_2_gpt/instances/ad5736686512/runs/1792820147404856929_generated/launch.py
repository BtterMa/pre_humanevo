import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ad5736686512/batch_source/django-676bd084f2509f4201561d5c77ed4ecbd157bfa0/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ad5736686512/batch_source/django-676bd084f2509f4201561d5c77ed4ecbd157bfa0')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ad5736686512/batch_source/django-676bd084f2509f4201561d5c77ed4ecbd157bfa0/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='set_many' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ad5736686512/batch_source/django-676bd084f2509f4201561d5c77ed4ecbd157bfa0/django/core/cache/backends/redis.py' and 132<=frame.f_code.co_firstlineno<=145: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/ad5736686512/runs/1792820147404856929_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'cache.tests.RedisCacheTests.test_cache_client_class', 'cache.tests.RedisCacheTests.test_get_backend_timeout_method', 'cache.tests.RedisCacheTests.test_get_connection_pool_index', 'cache.tests.RedisCacheTests.test_get_connection_pool', 'cache.tests.RedisCacheTests.test_get_client', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
