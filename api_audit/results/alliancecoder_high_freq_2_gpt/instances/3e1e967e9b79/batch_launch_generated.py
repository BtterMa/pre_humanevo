import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/batch_source/django-fdf0f625216cc5a70d28a3ac9a41f41935f1827c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/batch_source/django-fdf0f625216cc5a70d28a3ac9a41f41935f1827c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/batch_source/django-fdf0f625216cc5a70d28a3ac9a41f41935f1827c/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='register_instance_lookup' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/batch_source/django-fdf0f625216cc5a70d28a3ac9a41f41935f1827c/django/db/models/query_utils.py' and 272<=frame.f_code.co_firstlineno<=276: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/3e1e967e9b79/runs/1792820050012435186_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'custom_lookups.tests.LookupTests.test_lookups_caching', 'custom_lookups.tests.RegisterLookupTests.test_instance_lookup', 'custom_lookups.tests.RegisterLookupTests.test_instance_lookup_override_class_lookups', 'custom_lookups.tests.RegisterLookupTests.test_instance_lookup_override', 'custom_lookups.tests.RegisterLookupTests.test_transform_on_field', 'custom_lookups.tests.RegisterLookupTests.test_instance_related_lookup', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
