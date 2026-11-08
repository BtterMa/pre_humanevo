import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/batch_source/astropy-a3c27114b964dd287f078c8d14cd10574ae4fba2/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/batch_source/astropy-a3c27114b964dd287f078c8d14cd10574ae4fba2')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/batch_source/astropy-a3c27114b964dd287f078c8d14cd10574ae4fba2/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_comparison_decorator' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/batch_source/astropy-a3c27114b964dd287f078c8d14cd10574ae4fba2/astropy/cosmology/funcs/comparison.py' and 160<=frame.f_code.co_firstlineno<=183: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/f5ca38f748a1/runs/1792820052498073987_parse_formats_api_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_convert or test_cosmology_equal_equivalent or test_cosmology_equal_equivalent_format_specify or test_cosmology_equal_format_auto or test_cosmology_equal_format_error or test_cosmology_equal_format_specify or test_cosmology_equal_simple or test_cosmology_equal_too_many_cosmo or test_cosmology_not_equal_equivalent or test_cosmology_not_equal_equivalent_format_specify or test_cosmology_not_equal_format_auto or test_cosmology_not_equal_format_error or test_cosmology_not_equal_format_specify or test_cosmology_not_equal_simple or test_cosmology_not_equal_too_many_cosmo or test_parse_format_error_noncosmology_cant_convert or test_parse_format_error_wrong_format or test_parse_format_vectorized or test_parse_formats_vectorized or test_shortcut', 'astropy/cosmology/funcs/tests/test_comparison.py', 'astropy/cosmology/funcs/tests/test_funcs.py']))
