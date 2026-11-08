import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/batch_source/django-795da6306a048b18c0158496b0d49e8e4f197a32/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/batch_source/django-795da6306a048b18c0158496b0d49e8e4f197a32')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/batch_source/django-795da6306a048b18c0158496b0d49e8e4f197a32/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__xor__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/batch_source/django-795da6306a048b18c0158496b0d49e8e4f197a32/django/db/models/query.py' and 399<=frame.f_code.co_firstlineno<=404: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8241649609f8/runs/1792820758766637063_xor_setop_preconditions/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'aggregation_regress.tests.AggregationTests.test_filter_aggregates_xor_connector', 'aggregation_regress.tests.AggregationTests.test_filter_aggregates_negated_xor_connector', 'expressions.tests.CombinableTests.test_xor', 'expressions.tests.CombinableTests.test_reversed_xor', 'queries.test_q.QTests.test_combine_xor_empty', 'queries.test_q.QTests.test_combine_empty_copy', 'queries.test_q.QTests.test_combine_xor_both_empty', 'queries.test_q.QTests.test_combine_not_q_object', 'queries.test_q.QTests.test_combine_negated_boolean_expression', 'queries.test_q.QTests.test_deconstruct_xor', 'queries.test_q.QTests.test_reconstruct_xor', 'queries.test_qs_combinators.QuerySetSetOperationTests.test_operator_on_combined_qs_error', 'queries.tests.Queries5Tests.test_ticket5261', 'queries.tests.Queries6Tests.test_xor_subquery', 'queries.tests.QuerySetBitwiseOperationTests.test_xor_with_rhs_slice', 'queries.tests.QuerySetBitwiseOperationTests.test_xor_with_lhs_slice', 'queries.tests.QuerySetBitwiseOperationTests.test_xor_with_both_slice', 'queries.tests.QuerySetBitwiseOperationTests.test_xor_with_both_slice_and_ordering', 'xor_lookups.tests.XorLookupsTests.test_filter', 'xor_lookups.tests.XorLookupsTests.test_filter_negated', 'xor_lookups.tests.XorLookupsTests.test_exclude', 'xor_lookups.tests.XorLookupsTests.test_stages', 'xor_lookups.tests.XorLookupsTests.test_pk_q', 'xor_lookups.tests.XorLookupsTests.test_empty_in', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
