import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_result_as_distribution' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/batch_source/astropy-c1942395eef233d9c60e19fc523fa24c320bd672/astropy/uncertainty/core.py' and 284<=frame.f_code.co_firstlineno<=323: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4a44dc153642/runs/1792820048022719254_distribution_constructor_guard/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_distr_angle_view_as_quantity or test_distr_cannot_view_new_dtype or test_distr_view_different_dtype1 or test_distr_view_different_dtype2 or test_earthlocation_geocentric_distribution or test_earthlocation_geodetic_distribution or test_getitem or test_getitem_bad or test_init or test_init_via_structured_distribution or test_init_via_structured_samples or test_invalid_input or test_setitem or test_setitem_field or test_setitem_index_slice or test_setup', 'astropy/coordinates/tests/test_earth.py', 'astropy/uncertainty/tests/test_containers.py', 'astropy/uncertainty/tests/test_distribution.py']))
