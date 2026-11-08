import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/batch_source/django-441103a04d1d167dc870eaaf90e3fba974f67c93/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/batch_source/django-441103a04d1d167dc870eaaf90e3fba974f67c93')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/batch_source/django-441103a04d1d167dc870eaaf90e3fba974f67c93/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='validate' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/batch_source/django-441103a04d1d167dc870eaaf90e3fba974f67c93/django/contrib/postgres/constraints.py' and 204<=frame.f_code.co_firstlineno<=213: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/434c9b5ae514/runs/1792820757246427236_constraint_error_import_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'constraints.tests.BaseConstraintTests.test_validate', 'constraints.tests.BaseConstraintTests.test_default_violation_error_message', 'constraints.tests.BaseConstraintTests.test_custom_violation_error_message', 'constraints.tests.CheckConstraintTests.test_validate', 'constraints.tests.CheckConstraintTests.test_validate_boolean_expressions', 'constraints.tests.CheckConstraintTests.test_validate_rawsql_expressions_noop', 'constraints.tests.UniqueConstraintTests.test_model_validation', 'constraints.tests.UniqueConstraintTests.test_model_validation_with_condition', 'constraints.tests.UniqueConstraintTests.test_validate', 'constraints.tests.UniqueConstraintTests.test_validate_condition', 'constraints.tests.UniqueConstraintTests.test_validate_expression', 'constraints.tests.UniqueConstraintTests.test_validate_expression_condition', 'invalid_models_tests.test_models.ConstraintsTests.test_check_constraint_raw_sql_check', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_validate_range_adjacent', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_check_constraints', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_check_constraints_on_child_model', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_check_constraints_disabled', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_unique_constraints', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_unique_constraints_disabled', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_partial_unique_constraints', 'validation.test_constraints.PerformConstraintChecksTest.test_full_clean_with_partial_unique_constraints_disabled', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
