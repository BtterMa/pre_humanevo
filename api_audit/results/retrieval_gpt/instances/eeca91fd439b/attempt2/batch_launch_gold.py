import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/batch_source/pvlib-python-12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/batch_source/pvlib-python-12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/batch_source/pvlib-python-12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_solcast_historic' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/batch_source/pvlib-python-12ba8ee00dbe1cae3d4b4b4d8c0098f9144156e3/pvlib/iotools/solcast.py' and 132<=frame.f_code.co_firstlineno<=235: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/eeca91fd439b/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/iotools/test_solcast.py::test__get_solcast', 'pvlib/tests/iotools/test_solcast.py::test_get_solcast_live', 'pvlib/tests/iotools/test_solcast.py::test_get_solcast_tmy', 'pvlib/tests/iotools/test_solcast.py::test_solcast2pvlib', 'pvlib/tests/iotools/test_solcast.py::test_get_solcast_historic', 'pvlib/tests/iotools/test_solcast.py::test_get_solcast_forecast', 'pvlib/tests/iotools/test_solcast.py::test_raises_exception']))
