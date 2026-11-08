import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='from_dict' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_source/marshmallow-51238065d87d788532e50894ea52dafee1c97753/src/marshmallow/schema.py' and 413<=frame.f_code.co_firstlineno<=420: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9bdb2af67992/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'tests/test_schema.py::TestFromDict::test_generates_schema', 'tests/test_schema.py::TestFromDict::test_name', 'tests/test_schema.py::TestFromDict::test_generated_schemas_are_not_registered', 'tests/test_schema.py::TestFromDict::test_meta_options_are_applied']))
