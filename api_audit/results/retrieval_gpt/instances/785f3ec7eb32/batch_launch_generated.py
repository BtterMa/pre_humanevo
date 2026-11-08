import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/785f3ec7eb32/batch_source/astropy-88790514bdf248e43c2fb15ee18cfd3390846145/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/785f3ec7eb32/batch_source/astropy-88790514bdf248e43c2fb15ee18cfd3390846145')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/785f3ec7eb32/batch_source/astropy-88790514bdf248e43c2fb15ee18cfd3390846145/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/785f3ec7eb32/batch_source/astropy-88790514bdf248e43c2fb15ee18cfd3390846145/astropy/table/row.py' and 109<=frame.f_code.co_firstlineno<=127: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/785f3ec7eb32/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'astropy/table/tests/test_row.py::test_row_get']))
