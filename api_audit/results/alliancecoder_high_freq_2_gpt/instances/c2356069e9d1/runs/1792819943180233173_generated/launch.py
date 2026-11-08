import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='write_html_table' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/astropy/cosmology/io/html.py' and 95<=frame.f_code.co_firstlineno<=130: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c2356069e9d1/runs/1792819943180233173_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_expected_readwrite_io or test_readwrite_complete_info or test_readwrite_from_subclass_complete_info or test_readwrite_html_mutlirow or test_readwrite_html_subclass_partial_info or test_readwrite_html_table_instance or test_readwrite_reader_class_mismatch or test_rename_direct_html_table_columns or test_rename_html_table_columns or test_to_html_table_bad_index or test_to_html_table_cls or test_to_html_table_failed_cls or test_write_methods_have_explicit_kwarg_overwrite', 'astropy/cosmology/io/tests/test_.py', 'astropy/cosmology/io/tests/test_html.py', 'astropy/cosmology/tests/test_connect.py']))
