import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/batch_source/django-321ecb40f4da842926e1bc07e11df4aabe53ca4b/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/batch_source/django-321ecb40f4da842926e1bc07e11df4aabe53ca4b')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/batch_source/django-321ecb40f4da842926e1bc07e11df4aabe53ca4b/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_refs' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/batch_source/django-321ecb40f4da842926e1bc07e11df4aabe53ca4b/django/db/models/expressions.py' and 408<=frame.f_code.co_firstlineno<=412: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/86e501496586/runs/1792820211520518930_expression_children_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'aggregation.tests.AggregateAnnotationPruningTests.test_unused_aliased_aggregate_pruned', 'aggregation.tests.AggregateAnnotationPruningTests.test_non_aggregate_annotation_pruned', 'aggregation.tests.AggregateAnnotationPruningTests.test_unreferenced_aggregate_annotation_pruned', 'aggregation.tests.AggregateAnnotationPruningTests.test_referenced_aggregate_annotation_kept', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
