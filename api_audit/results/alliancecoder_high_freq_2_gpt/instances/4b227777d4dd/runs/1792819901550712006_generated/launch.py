import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_convert_from_variance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4b227777d4dd/batch_source/astropy-b6769c18c0881b6d290e543e9334c25043018b3f/astropy/nddata/nduncertainty.py' and 790<=frame.f_code.co_firstlineno<=796: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4b227777d4dd/runs/1792819901550712006_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_conversion_to_from_variance_supported or test_self_conversion_via_variance_not_supported or test_self_conversion_via_variance_supported', 'astropy/nddata/tests/test_nduncertainty.py']))
