import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f369cb89fc62/batch_source/django-555e3a848e7ac13580371c7eafbc89195fee6ea9/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f369cb89fc62/batch_source/django-555e3a848e7ac13580371c7eafbc89195fee6ea9')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f369cb89fc62/batch_source/django-555e3a848e7ac13580371c7eafbc89195fee6ea9/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_deferrable_constraint_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f369cb89fc62/batch_source/django-555e3a848e7ac13580371c7eafbc89195fee6ea9/django/db/backends/base/schema.py' and 1078<=frame.f_code.co_firstlineno<=1085: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f369cb89fc62/runs/1792820088139985220_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'constraints.tests.UniqueConstraintTests.test_eq_with_deferrable', 'constraints.tests.UniqueConstraintTests.test_repr_with_deferrable', 'constraints.tests.UniqueConstraintTests.test_deconstruction_with_deferrable', 'constraints.tests.UniqueConstraintTests.test_initially_deferred_database_constraint', 'constraints.tests.UniqueConstraintTests.test_initially_immediate_database_constraint', 'constraints.tests.UniqueConstraintTests.test_deferrable_with_condition', 'constraints.tests.UniqueConstraintTests.test_invalid_defer_argument', 'invalid_models_tests.test_models.ConstraintsTests.test_deferrable_unique_constraint', 'invalid_models_tests.test_models.ConstraintsTests.test_deferrable_unique_constraint_required_db_features', 'migrations.test_operations.OperationTests.test_create_model_with_deferred_unique_constraint', 'migrations.test_operations.OperationTests.test_add_deferred_unique_constraint', 'migrations.test_operations.OperationTests.test_remove_deferred_unique_constraint', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
