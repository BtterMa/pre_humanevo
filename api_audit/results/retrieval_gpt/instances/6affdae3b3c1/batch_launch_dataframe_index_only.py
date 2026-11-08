import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='complete_irradiance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_source/pvlib-python-dd6062afdf86ac113ac53d7a493710f5c79b8935/pvlib/irradiance.py' and 2954<=frame.f_code.co_firstlineno<=3000: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6affdae3b3c1/batch_dataframe_index_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_mock', 'pvlib/tests/test_irradiance.py::test_perez', 'pvlib/tests/test_irradiance.py::test_perez_components', 'pvlib/tests/test_irradiance.py::test_perez_negative_horizon', 'pvlib/tests/test_irradiance.py::test_perez_arrays', 'pvlib/tests/test_irradiance.py::test_poa_components', 'pvlib/tests/test_irradiance.py::test_gti_dirint', 'pvlib/tests/test_irradiance.py::test_kt_kt_prime_factor', 'pvlib/tests/test_irradiance.py::test_clearsky_index', 'pvlib/tests/test_irradiance.py::test_clearness_index', 'pvlib/tests/test_irradiance.py::test_clearness_index_zenith_independent', 'pvlib/tests/test_irradiance.py::test_complete_irradiance']))
