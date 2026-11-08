import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cd70bea023f7/batch_source/django-1b08e9bf7d88dbad9324f462e5fc7ec582aef3cc/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cd70bea023f7/batch_source/django-1b08e9bf7d88dbad9324f462e5fc7ec582aef3cc')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cd70bea023f7/batch_source/django-1b08e9bf7d88dbad9324f462e5fc7ec582aef3cc/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='remove_constraint' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cd70bea023f7/batch_source/django-1b08e9bf7d88dbad9324f462e5fc7ec582aef3cc/django/db/backends/mysql/schema.py' and 121<=frame.f_code.co_firstlineno<=125: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/cd70bea023f7/runs/1792820118135298822_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'schema.tests.SchemaTests.test_composed_index_with_fk', 'schema.tests.SchemaTests.test_composed_desc_index_with_fk', 'schema.tests.SchemaTests.test_composed_func_index_with_fk', 'schema.tests.SchemaTests.test_composed_desc_func_index_with_fk', 'schema.tests.SchemaTests.test_composed_constraint_with_fk', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
