import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/batch_source/django-594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/batch_source/django-594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/batch_source/django-594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='prepare_join_on_clause' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/batch_source/django-594fcc2b7427f7baf2cf1a2d7cd2be61467df0c3/django/db/backends/postgresql/operations.py' and 418<=frame.f_code.co_firstlineno<=429: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/2fca346db656/runs/1792820747771973604_join_field_names_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'backends.base.test_operations.SimpleDatabaseOperationTests.test_prepare_join_on_clause', 'backends.postgresql.test_operations.PostgreSQLOperationsTests.test_prepare_join_on_clause_same_type', 'backends.postgresql.test_operations.PostgreSQLOperationsTests.test_prepare_join_on_clause_different_types', 'foreign_object.tests.GetJoiningDeprecationTests.test_foreign_object_get_joining_columns_warning', 'foreign_object.tests.GetJoiningDeprecationTests.test_foreign_object_get_reverse_joining_columns_warning', 'foreign_object.tests.GetJoiningDeprecationTests.test_foreign_object_rel_get_joining_columns_warning', 'foreign_object.tests.GetJoiningDeprecationTests.test_join_get_joining_columns_warning', 'generic_relations_regress.tests.GenericRelationTests.test_charlink_filter', 'generic_relations_regress.tests.GenericRelationTests.test_textlink_filter', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
