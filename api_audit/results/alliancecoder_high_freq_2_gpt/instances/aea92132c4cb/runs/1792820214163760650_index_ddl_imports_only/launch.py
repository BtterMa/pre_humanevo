import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/batch_source/django-9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/batch_source/django-9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/batch_source/django-9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_create_index_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/batch_source/django-9a88e43aeba6cc85ffb2a48a06c296ccf68e0d71/django/db/backends/postgresql/schema.py' and 175<=frame.f_code.co_firstlineno<=205: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/aea92132c4cb/runs/1792820214163760650_index_ddl_imports_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'postgres_tests.test_operations.AddIndexConcurrentlyTests.test_requires_atomic_false', 'postgres_tests.test_operations.AddIndexConcurrentlyTests.test_add', 'postgres_tests.test_operations.AddIndexConcurrentlyTests.test_add_other_index_type', 'postgres_tests.test_operations.AddIndexConcurrentlyTests.test_add_with_options', 'postgres_tests.test_operations.RemoveIndexConcurrentlyTests.test_requires_atomic_false', 'postgres_tests.test_operations.RemoveIndexConcurrentlyTests.test_remove', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
