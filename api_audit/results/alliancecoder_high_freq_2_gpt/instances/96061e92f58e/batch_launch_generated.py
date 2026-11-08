import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/96061e92f58e/batch_source/django-580e644f24f1c5ae5b94784fb73a9953a178fd26/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/96061e92f58e/batch_source/django-580e644f24f1c5ae5b94784fb73a9953a178fd26')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/96061e92f58e/batch_source/django-580e644f24f1c5ae5b94784fb73a9953a178fd26/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_add_script_prefix' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/96061e92f58e/batch_source/django-580e644f24f1c5ae5b94784fb73a9953a178fd26/django/conf/__init__.py' and 113<=frame.f_code.co_firstlineno<=124: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/96061e92f58e/runs/1792820086077816393_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'file_storage.tests.FileStorageTests.test_setting_changed', 'settings_tests.tests.MediaURLStaticURLPrefixTest.test_not_prefixed', 'settings_tests.tests.MediaURLStaticURLPrefixTest.test_add_script_name_prefix', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
