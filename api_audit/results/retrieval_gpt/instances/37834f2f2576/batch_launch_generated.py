import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/37834f2f2576/batch_source/django-4bb27c87194729c0a3d8b41f1af7012afc5f2a15/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/37834f2f2576/batch_source/django-4bb27c87194729c0a3d8b41f1af7012afc5f2a15')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/37834f2f2576/batch_source/django-4bb27c87194729c0a3d8b41f1af7012afc5f2a15/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_sqlite_prepare_dtdelta_param' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/37834f2f2576/batch_source/django-4bb27c87194729c0a3d8b41f1af7012afc5f2a15/django/db/backends/sqlite3/base.py' and 551<=frame.f_code.co_firstlineno<=556: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/37834f2f2576/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'expressions.tests.FTimeDeltaTests.test_durationfield_multiply_divide', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
