import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/batch_source/django-27aa7035f57f0db30b6632e4274e18b430906799/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/batch_source/django-27aa7035f57f0db30b6632e4274e18b430906799')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/batch_source/django-27aa7035f57f0db30b6632e4274e18b430906799/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_async_generator' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/batch_source/django-27aa7035f57f0db30b6632e4274e18b430906799/django/db/models/query.py' and 50<=frame.f_code.co_firstlineno<=70: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/da4ea2a5506f/runs/1792820749330113687_iterator_and_asyncio_import/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'async_queryset.tests.AsyncQuerySetTest.test_async_iteration', 'async_queryset.tests.AsyncQuerySetTest.test_aiterator', 'async_queryset.tests.AsyncQuerySetTest.test_aiterator_prefetch_related', 'async_queryset.tests.AsyncQuerySetTest.test_aiterator_invalid_chunk_size', 'async_queryset.tests.AsyncQuerySetTest.test_acount', 'async_queryset.tests.AsyncQuerySetTest.test_acount_cached_result', 'async_queryset.tests.AsyncQuerySetTest.test_aget', 'async_queryset.tests.AsyncQuerySetTest.test_acreate', 'async_queryset.tests.AsyncQuerySetTest.test_aget_or_create', 'async_queryset.tests.AsyncQuerySetTest.test_aupdate_or_create', 'async_queryset.tests.AsyncQuerySetTest.test_abulk_create', 'async_queryset.tests.AsyncQuerySetTest.test_abulk_update', 'async_queryset.tests.AsyncQuerySetTest.test_ain_bulk', 'async_queryset.tests.AsyncQuerySetTest.test_alatest', 'async_queryset.tests.AsyncQuerySetTest.test_aearliest', 'async_queryset.tests.AsyncQuerySetTest.test_afirst', 'async_queryset.tests.AsyncQuerySetTest.test_alast', 'async_queryset.tests.AsyncQuerySetTest.test_aaggregate', 'async_queryset.tests.AsyncQuerySetTest.test_aexists', 'async_queryset.tests.AsyncQuerySetTest.test_acontains', 'async_queryset.tests.AsyncQuerySetTest.test_aupdate', 'async_queryset.tests.AsyncQuerySetTest.test_adelete', 'async_queryset.tests.AsyncQuerySetTest.test_aexplain', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
