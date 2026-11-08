import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/batch_source/django-cf79f92abee2ff5fd4fdcc1a124129a9773805b8/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/batch_source/django-cf79f92abee2ff5fd4fdcc1a124129a9773805b8')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/batch_source/django-cf79f92abee2ff5fd4fdcc1a124129a9773805b8/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_expression_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/batch_source/django-cf79f92abee2ff5fd4fdcc1a124129a9773805b8/django/contrib/postgres/constraints.py' and 36<=frame.f_code.co_firstlineno<=51: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3ada92f28b4c/runs/1792820753238531278_constraint_expression_resolution/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_invalid_condition', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_invalid_index_type', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_invalid_expressions', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_empty_expressions', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_repr', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_eq', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_deconstruct', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_deconstruct_index_type', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_deconstruct_condition', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_range_overlaps_custom', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_range_overlaps', 'postgres_tests.test_constraints.ExclusionConstraintTests.test_range_adjacent', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
