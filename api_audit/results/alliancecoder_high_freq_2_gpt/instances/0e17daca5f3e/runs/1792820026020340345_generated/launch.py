import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/batch_source/django-bc91f27a86090b4c688b56cd4e37f95eebe6e969/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/batch_source/django-bc91f27a86090b4c688b56cd4e37f95eebe6e969')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/batch_source/django-bc91f27a86090b4c688b56cd4e37f95eebe6e969/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_format_names_with_class' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/batch_source/django-bc91f27a86090b4c688b56cd4e37f95eebe6e969/django/db/models/options.py' and 210<=frame.f_code.co_firstlineno<=217: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0e17daca5f3e/runs/1792820026020340345_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'check_framework.test_model_checks.IndexNameTests.test_no_collision_abstract_model_interpolation', 'check_framework.test_model_checks.IndexNameTests.test_no_collision_across_apps_interpolation', 'check_framework.test_model_checks.ConstraintNameTests.test_no_collision_abstract_model_interpolation', 'check_framework.test_model_checks.ConstraintNameTests.test_no_collision_across_apps_interpolation', 'constraints.tests.CheckConstraintTests.test_name', 'constraints.tests.CheckConstraintTests.test_abstract_name', 'migrations.test_state.ModelStateTests.test_abstract_model_children_inherit_indexes', 'migrations.test_state.ModelStateTests.test_explicit_index_name', 'model_indexes.tests.SimpleIndexesTests.test_name_set', 'model_indexes.tests.SimpleIndexesTests.test_abstract_children', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
