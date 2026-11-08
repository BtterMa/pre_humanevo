import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4fc82b26aecb/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4fc82b26aecb/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4fc82b26aecb/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_not_implemented_or_raise' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4fc82b26aecb/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/astropy/uncertainty/core.py' and 335<=frame.f_code.co_firstlineno<=367: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4fc82b26aecb/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', 'astropy/coordinates/tests/test_earth.py', 'astropy/uncertainty/tests/test_containers.py', 'astropy/uncertainty/tests/test_distribution.py']))
