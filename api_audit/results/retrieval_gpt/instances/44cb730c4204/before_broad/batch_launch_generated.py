import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/44cb730c4204/batch_source/django-7f612eda80db1c1c8e502aced54c2062080eae46/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/44cb730c4204/batch_source/django-7f612eda80db1c1c8e502aced54c2062080eae46')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/44cb730c4204/batch_source/django-7f612eda80db1c1c8e502aced54c2062080eae46/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='data_type_check_constraints' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/44cb730c4204/batch_source/django-7f612eda80db1c1c8e502aced54c2062080eae46/django/db/backends/mysql/base.py' and 332<=frame.f_code.co_firstlineno<=359: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/44cb730c4204/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'introspection.tests.IntrospectionTests.test_get_constraints', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
