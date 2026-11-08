import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/872261620421/batch_source/django-37f02c47f8eb4d6e7b3c22401dba57b00780dc5d/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/872261620421/batch_source/django-37f02c47f8eb4d6e7b3c22401dba57b00780dc5d')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/872261620421/batch_source/django-37f02c47f8eb4d6e7b3c22401dba57b00780dc5d/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='supported_explain_formats' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/872261620421/batch_source/django-37f02c47f8eb4d6e7b3c22401dba57b00780dc5d/django/db/backends/mysql/features.py' and 124<=frame.f_code.co_firstlineno<=129: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/872261620421/runs/1792820081323316607_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'queries.test_explain.ExplainTests.test_mysql_text_to_traditional', 'queries.test_explain.ExplainTests.test_mysql_analyze', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
