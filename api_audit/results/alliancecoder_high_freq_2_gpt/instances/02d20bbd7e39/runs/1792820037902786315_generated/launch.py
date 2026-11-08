import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/02d20bbd7e39/batch_source/django-d02b2aa11e5b6c351a9a2c0673c23569889f90d6/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/02d20bbd7e39/batch_source/django-d02b2aa11e5b6c351a9a2c0673c23569889f90d6')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/02d20bbd7e39/batch_source/django-d02b2aa11e5b6c351a9a2c0673c23569889f90d6/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='Migration' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/02d20bbd7e39/batch_source/django-d02b2aa11e5b6c351a9a2c0673c23569889f90d6/django/db/migrations/recorder.py' and 24<=frame.f_code.co_firstlineno<=43: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/02d20bbd7e39/runs/1792820037902786315_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'postgres_tests.test_integration.PostgresIntegrationTests.test_check', '--settings=_audit_pg_settings', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
