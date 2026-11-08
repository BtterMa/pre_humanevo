import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='from_dict' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/src/marshmallow/schema.py' and 413<=frame.f_code.co_firstlineno<=428: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9bdb2af67992/runs/1792820975800197817_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_generated_schemas_are_not_registered or test_generates_schema or test_meta_options_are_applied or test_name', 'tests/test_schema.py']))
