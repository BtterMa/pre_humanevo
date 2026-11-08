import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c6f3ac57944a/batch_source/django-406dba04e1482a308cad74e3d06c050c76ba2d16/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c6f3ac57944a/batch_source/django-406dba04e1482a308cad74e3d06c050c76ba2d16')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c6f3ac57944a/batch_source/django-406dba04e1482a308cad74e3d06c050c76ba2d16/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='allows_group_by_selected_pks_on_model' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c6f3ac57944a/batch_source/django-406dba04e1482a308cad74e3d06c050c76ba2d16/django/db/backends/base/features.py' and 317<=frame.f_code.co_firstlineno<=321: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c6f3ac57944a/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'aggregation_regress.tests.AggregationTests.test_aggregate_unmanaged_model_as_tables', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
