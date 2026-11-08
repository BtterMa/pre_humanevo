import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5d389f5e2e34/batch_source/pvlib-python-0bc5a53dedd8aa9e553c732a31003ce020bc2f54/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5d389f5e2e34/batch_source/pvlib-python-0bc5a53dedd8aa9e553c732a31003ce020bc2f54')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5d389f5e2e34/batch_source/pvlib-python-0bc5a53dedd8aa9e553c732a31003ce020bc2f54/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_srml' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5d389f5e2e34/batch_source/pvlib-python-0bc5a53dedd8aa9e553c732a31003ce020bc2f54/pvlib/iotools/srml.py' and 233<=frame.f_code.co_firstlineno<=321: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/5d389f5e2e34/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/iotools/test_srml.py::test_get_srml', 'pvlib/tests/iotools/test_srml.py::test_read_srml_month_from_solardat', 'pvlib/tests/iotools/test_srml.py::test_15_minute_dt_index', 'pvlib/tests/iotools/test_srml.py::test_hourly_dt_index', 'pvlib/tests/iotools/test_srml.py::test_get_srml_hourly', 'pvlib/tests/iotools/test_srml.py::test_get_srml_minute', 'pvlib/tests/iotools/test_srml.py::test_get_srml_nonexisting_month_warning']))
