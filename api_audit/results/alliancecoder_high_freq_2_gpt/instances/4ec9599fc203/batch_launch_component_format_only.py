import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/batch_source/astropy-d64fc339429487631173fc5f81dd0130cc54fa3d/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/batch_source/astropy-d64fc339429487631173fc5f81dd0130cc54fa3d')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/batch_source/astropy-d64fc339429487631173fc5f81dd0130cc54fa3d/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_multi_comps' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/batch_source/astropy-d64fc339429487631173fc5f81dd0130cc54fa3d/astropy/time/formats.py' and 2374<=frame.f_code.co_firstlineno<=2402: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/4ec9599fc203/runs/1792820048021116226_component_format_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_format_typeerror or test_get_time_fmt_exception_messages or test_quantity_output_errors or test_quantity_str_basic or test_quantity_str_internal_precision or test_quantity_str_invalid or test_quantity_str_multi_comps_overflow or test_quantity_str_out_subfmt or test_quantity_str_out_subfmt_from_non_quantity_str or test_quantity_str_out_subfmt_precision or test_quantity_str_out_subfmt_to_value_subfmt or test_quantity_str_precision or test_quantity_str_val_type_error or test_quantity_str_zero_value or test_time_delta_to_value_validation_error', 'astropy/time/tests/test_basic.py', 'astropy/time/tests/test_delta.py', 'astropy/time/tests/test_quantity_interaction.py']))
