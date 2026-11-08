import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='faiman_rad' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_source/pvlib-python-e8da6a5bb699d07219aa847eda9e73ef1cc8d856/pvlib/temperature.py' and 469<=frame.f_code.co_firstlineno<=493: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/a665a4592042/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_temperature.py::test_faiman_default', 'pvlib/tests/test_temperature.py::test_faiman_kwargs', 'pvlib/tests/test_temperature.py::test_faiman_list', 'pvlib/tests/test_temperature.py::test_faiman_ndarray', 'pvlib/tests/test_temperature.py::test_faiman_rad_no_ir', 'pvlib/tests/test_temperature.py::test_faiman_rad_ir']))
