import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source/django-61d5e57353bb811df7b5457a1856baee31299429/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source/django-61d5e57353bb811df7b5457a1856baee31299429')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source/django-61d5e57353bb811df7b5457a1856baee31299429/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_resolve_output_field' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source/django-61d5e57353bb811df7b5457a1856baee31299429/django/db/models/functions/math.py' and 175<=frame.f_code.co_firstlineno<=177: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/454f63ac30c8/batch_source_output_field_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'db_functions.math.test_round.RoundTests.test_null_with_precision', 'db_functions.math.test_round.RoundTests.test_null_with_negative_precision', 'db_functions.math.test_round.RoundTests.test_decimal_with_precision', 'db_functions.math.test_round.RoundTests.test_decimal_with_negative_precision', 'db_functions.math.test_round.RoundTests.test_float_with_precision', 'db_functions.math.test_round.RoundTests.test_float_with_negative_precision', 'db_functions.math.test_round.RoundTests.test_integer_with_precision', 'db_functions.math.test_round.RoundTests.test_integer_with_negative_precision', 'db_functions.math.test_round.RoundTests.test_unsupported_negative_precision', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
