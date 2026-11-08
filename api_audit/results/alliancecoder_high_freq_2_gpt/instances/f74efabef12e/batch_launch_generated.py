import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f74efabef12e/batch_source/django-060576b0abac460d72714e300aa709d1e7a87dd7/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f74efabef12e/batch_source/django-060576b0abac460d72714e300aa709d1e7a87dd7')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f74efabef12e/batch_source/django-060576b0abac460d72714e300aa709d1e7a87dd7/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='as_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f74efabef12e/batch_source/django-060576b0abac460d72714e300aa709d1e7a87dd7/django/db/backends/mysql/compiler.py' and 40<=frame.f_code.co_firstlineno<=83: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f74efabef12e/runs/1792820088702512271_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'update.tests.MySQLUpdateOrderByTest.test_order_by_update_on_unique_constraint', 'update.tests.MySQLUpdateOrderByTest.test_order_by_update_on_unique_constraint_annotation', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
