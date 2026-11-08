import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/batch_source/django-28e769dfe6a65bf604f5adc6a650ab47ba6b3bef/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/batch_source/django-28e769dfe6a65bf604f5adc6a650ab47ba6b3bef')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/batch_source/django-28e769dfe6a65bf604f5adc6a650ab47ba6b3bef/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='process_rhs' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/batch_source/django-28e769dfe6a65bf604f5adc6a650ab47ba6b3bef/django/db/models/lookups.py' and 558<=frame.f_code.co_firstlineno<=565: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb624dbe56eb/runs/1792820753091300635_uuid_direct_and_expression/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'model_fields.test_uuid.TestQuerying.test_exact', 'model_fields.test_uuid.TestQuerying.test_iexact', 'model_fields.test_uuid.TestQuerying.test_contains', 'model_fields.test_uuid.TestQuerying.test_icontains', 'model_fields.test_uuid.TestQuerying.test_startswith', 'model_fields.test_uuid.TestQuerying.test_istartswith', 'model_fields.test_uuid.TestQuerying.test_endswith', 'model_fields.test_uuid.TestQuerying.test_iendswith', 'model_fields.test_uuid.TestQuerying.test_filter_with_expr', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
