import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/13671077b66a/batch_source/pvlib-python-cfd6e78235e9eff55308f138d4dfe79317b72299/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/13671077b66a/batch_source/pvlib-python-cfd6e78235e9eff55308f138d4dfe79317b72299')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/13671077b66a/batch_source/pvlib-python-cfd6e78235e9eff55308f138d4dfe79317b72299/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='orgill_hollands' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/13671077b66a/batch_source/pvlib-python-cfd6e78235e9eff55308f138d4dfe79317b72299/pvlib/irradiance.py' and 2270<=frame.f_code.co_firstlineno<=2299: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/13671077b66a/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'pvlib/tests/test_irradiance.py::test_orgill_hollands']))
