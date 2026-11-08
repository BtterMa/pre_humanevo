import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_source/astropy-fe3486171d866c758d27470f0100c92f1d4c2f84/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_source/astropy-fe3486171d866c758d27470f0100c92f1d4c2f84')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_source/astropy-fe3486171d866c758d27470f0100c92f1d4c2f84/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_filter_non_finite' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_source/astropy-fe3486171d866c758d27470f0100c92f1d4c2f84/astropy/modeling/fitting.py' and 1173<=frame.f_code.co_firstlineno<=1185: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/8527a891e224/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'astropy/modeling/tests/test_fitters.py::test_non_finite_error', 'astropy/modeling/tests/test_fitters.py::test_non_finite_filter_1D', 'astropy/modeling/tests/test_fitters.py::test_non_finite_filter_2D']))
