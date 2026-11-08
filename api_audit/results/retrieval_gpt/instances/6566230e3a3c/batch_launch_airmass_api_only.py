import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_calc_delta' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_source/pvlib-python-46851d91bb70e9b5521feb7ec119b057ec3d7f70/pvlib/irradiance.py' and 1225<=frame.f_code.co_firstlineno<=1252: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6566230e3a3c/batch_airmass_api_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_irradiance.py::test_perez_driesse', 'pvlib/tests/test_irradiance.py::test_perez_driesse_airmass', 'pvlib/tests/test_irradiance.py::test_perez_driesse_components', 'pvlib/tests/test_irradiance.py::test_perez_driesse_arrays', 'pvlib/tests/test_irradiance.py::test_perez_driesse_scalar', 'pvlib/tests/test_irradiance.py::test_get_total_irradiance']))
