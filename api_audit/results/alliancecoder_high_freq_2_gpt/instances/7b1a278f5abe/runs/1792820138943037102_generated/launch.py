import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/batch_source/django-2a0116266c4d81bd1cc4e3ea20efe9a7874f481b/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/batch_source/django-2a0116266c4d81bd1cc4e3ea20efe9a7874f481b')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/batch_source/django-2a0116266c4d81bd1cc4e3ea20efe9a7874f481b/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='resolve_expression' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/batch_source/django-2a0116266c4d81bd1cc4e3ea20efe9a7874f481b/django/contrib/postgres/aggregates/mixins.py' and 18<=frame.f_code.co_firstlineno<=20: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7b1a278f5abe/runs/1792820138943037102_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_array_agg_charfield', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_array_agg_charfield_ordering', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_array_agg_integerfield_ordering', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_array_agg_booleanfield_ordering', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_string_agg_charfield', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_string_agg_charfield_ordering', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_orderable_agg_alternative_fields', 'postgres_tests.test_aggregates.TestGeneralAggregate.test_json_agg', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
