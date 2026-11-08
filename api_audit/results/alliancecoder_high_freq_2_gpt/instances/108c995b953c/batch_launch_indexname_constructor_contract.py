import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/batch_source/django-ce69e34bd646558bb44ea92cecfd98b345a0b3e0/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/batch_source/django-ce69e34bd646558bb44ea92cecfd98b345a0b3e0')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/batch_source/django-ce69e34bd646558bb44ea92cecfd98b345a0b3e0/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_unique_constraint_name' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/batch_source/django-ce69e34bd646558bb44ea92cecfd98b345a0b3e0/django/db/backends/base/schema.py' and 1606<=frame.f_code.co_firstlineno<=1610: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/108c995b953c/runs/1792820749258199624_indexname_constructor_contract/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'migrations.test_operations.OperationTests.test_remove_unique_together_on_pk_field', 'migrations.test_operations.OperationTests.test_remove_unique_together_on_unique_field', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
