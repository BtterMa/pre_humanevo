import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_convert_from_variance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/astropy/nddata/nduncertainty.py' and 790<=frame.f_code.co_firstlineno<=801: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/4b227777d4dd/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'astropy/nddata/tests/test_nduncertainty.py::test_self_conversion_via_variance_supported', 'astropy/nddata/tests/test_nduncertainty.py::test_conversion_to_from_variance_supported', 'astropy/nddata/tests/test_nduncertainty.py::test_self_conversion_via_variance_not_supported']))
