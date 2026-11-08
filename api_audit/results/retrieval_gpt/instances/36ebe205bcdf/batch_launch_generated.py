import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_source/pvlib-python-5596be380227cc71ef67fa066683f1edd22606b0/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_source/pvlib-python-5596be380227cc71ef67fa066683f1edd22606b0')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_source/pvlib-python-5596be380227cc71ef67fa066683f1edd22606b0/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='louche' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_source/pvlib-python-5596be380227cc71ef67fa066683f1edd22606b0/pvlib/irradiance.py' and 3122<=frame.f_code.co_firstlineno<=3146: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/36ebe205bcdf/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_irradiance.py::test_dirindex', 'pvlib/tests/test_irradiance.py::test_louche']))
