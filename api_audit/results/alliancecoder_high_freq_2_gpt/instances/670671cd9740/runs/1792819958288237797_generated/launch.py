import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/670671cd9740/batch_source/django-20e65a34aea0ace077033c84854dcf225e248f8c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/670671cd9740/batch_source/django-20e65a34aea0ace077033c84854dcf225e248f8c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/670671cd9740/batch_source/django-20e65a34aea0ace077033c84854dcf225e248f8c/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_rename_index_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/670671cd9740/batch_source/django-20e65a34aea0ace077033c84854dcf225e248f8c/django/db/backends/base/schema.py' and 1375<=frame.f_code.co_firstlineno<=1380: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/670671cd9740/runs/1792819958288237797_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'migrations.test_operations.OperationTests.test_rename_index', 'migrations.test_operations.OperationTests.test_rename_index_arguments', 'migrations.test_operations.OperationTests.test_rename_index_unnamed_index', 'migrations.test_operations.OperationTests.test_rename_index_unknown_unnamed_index', 'migrations.test_operations.OperationTests.test_rename_index_state_forwards', 'migrations.test_operations.OperationTests.test_rename_index_state_forwards_unnamed_index', 'migrations.test_optimizer.OptimizerTests.test_rename_index', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
