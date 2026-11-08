import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3346f2bbf6c3/batch_source/marshmallow-1be1b0cd7cacb42b0d547c3e9bc0d94704bbed1e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3346f2bbf6c3/batch_source/marshmallow-1be1b0cd7cacb42b0d547c3e9bc0d94704bbed1e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3346f2bbf6c3/batch_source/marshmallow-1be1b0cd7cacb42b0d547c3e9bc0d94704bbed1e/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__call__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3346f2bbf6c3/batch_source/marshmallow-1be1b0cd7cacb42b0d547c3e9bc0d94704bbed1e/src/marshmallow/validate.py' and 73<=frame.f_code.co_firstlineno<=93: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/3346f2bbf6c3/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'tests/test_deserialization.py::TestFieldDeserialization::test_email_field_deserialization', 'tests/test_validate.py::test_and']))
