import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b86b273ff34/batch_source/astropy-2ae987ba1160486e36eb315ee0e9d85cdbea5844/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b86b273ff34/batch_source/astropy-2ae987ba1160486e36eb315ee0e9d85cdbea5844')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b86b273ff34/batch_source/astropy-2ae987ba1160486e36eb315ee0e9d85cdbea5844/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='equivalent_nonflat' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b86b273ff34/batch_source/astropy-2ae987ba1160486e36eb315ee0e9d85cdbea5844/astropy/cosmology/flrw/base.py' and 1439<=frame.f_code.co_firstlineno<=1451: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6b86b273ff34/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'astropy/cosmology/tests/test_core.py::FlatCosmologyMixinTest::test_nonflat_class_', 'astropy/cosmology/tests/test_core.py::FlatCosmologyMixinTest::test_equivalent_nonflat', 'astropy/cosmology/tests/test_core.py::FlatCosmologyMixinTest::test_subclassing', 'astropy/cosmology/tests/test_core.py::test_nonflat_cls_multiple_nonflat_inheritance']))
