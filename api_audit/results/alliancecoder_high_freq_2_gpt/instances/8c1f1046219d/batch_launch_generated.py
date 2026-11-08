import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8c1f1046219d/batch_source/django-93e06f29787fce6f7c58acd9d1e17a7192a66c94/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8c1f1046219d/batch_source/django-93e06f29787fce6f7c58acd9d1e17a7192a66c94')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8c1f1046219d/batch_source/django-93e06f29787fce6f7c58acd9d1e17a7192a66c94/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='add_base_argument' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8c1f1046219d/batch_source/django-93e06f29787fce6f7c58acd9d1e17a7192a66c94/django/core/management/base.py' and 337<=frame.f_code.co_firstlineno<=343: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8c1f1046219d/runs/1792820144242856633_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_scripts.tests.ManageRunserverHelpOutput.test_suppressed_options', 'admin_scripts.tests.CommandTypes.test_help_default_options_with_custom_arguments', 'admin_scripts.tests.CommandTypes.test_suppress_base_options_command_help', 'admin_scripts.tests.CommandTypes.test_suppress_base_options_command_defaults', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
