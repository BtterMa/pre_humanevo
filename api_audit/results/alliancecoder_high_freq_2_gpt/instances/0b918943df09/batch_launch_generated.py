import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0b918943df09/batch_source/django-adb40d217ec57ade46b1394cfbf3c513dc669445/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0b918943df09/batch_source/django-adb40d217ec57ade46b1394cfbf3c513dc669445')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0b918943df09/batch_source/django-adb40d217ec57ade46b1394cfbf3c513dc669445/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='as_postgresql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0b918943df09/batch_source/django-adb40d217ec57ade46b1394cfbf3c513dc669445/django/db/models/functions/comparison.py' and 134<=frame.f_code.co_firstlineno<=140: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0b918943df09/runs/1792820004130727386_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'db_functions.comparison.test_json_object.JSONObjectTests.test_empty', 'db_functions.comparison.test_json_object.JSONObjectTests.test_basic', 'db_functions.comparison.test_json_object.JSONObjectTests.test_expressions', 'db_functions.comparison.test_json_object.JSONObjectTests.test_nested_json_object', 'db_functions.comparison.test_json_object.JSONObjectTests.test_nested_empty_json_object', 'db_functions.comparison.test_json_object.JSONObjectTests.test_textfield', 'db_functions.comparison.test_json_object.JSONObjectNotSupportedTests.test_not_supported', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
