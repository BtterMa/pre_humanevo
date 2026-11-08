import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='schlick_diffuse' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/65a699905c02/batch_source/pvlib-python-eefc35ccecfa92b4eebd19f96f5044f79e6b0bcf/pvlib/iam.py' and 807<=frame.f_code.co_firstlineno<=841: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/65a699905c02/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_iam.py::test_schlick', 'pvlib/tests/test_iam.py::test_schlick_diffuse']))
