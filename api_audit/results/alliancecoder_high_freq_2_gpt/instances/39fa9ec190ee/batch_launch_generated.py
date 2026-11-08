import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/39fa9ec190ee/batch_source/django-aaf9b558583d9bb75a0c9d53b135dc8c1b75b6a2/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/39fa9ec190ee/batch_source/django-aaf9b558583d9bb75a0c9d53b135dc8c1b75b6a2')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/39fa9ec190ee/batch_source/django-aaf9b558583d9bb75a0c9d53b135dc8c1b75b6a2/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='conditional_expression_supported_in_where_clause' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/39fa9ec190ee/batch_source/django-aaf9b558583d9bb75a0c9d53b135dc8c1b75b6a2/django/db/backends/mysql/operations.py' and 383<=frame.f_code.co_firstlineno<=390: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/39fa9ec190ee/runs/1792820053259701756_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'lookup.tests.LookupTests.test_exact_booleanfield', 'lookup.tests.LookupTests.test_exact_booleanfield_annotation', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
