import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_n_samples' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/astropy/uncertainty/function_helpers.py' and 80<=frame.f_code.co_firstlineno<=92: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7902699be42c/runs/1792820048020563398_distribution_receiver_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', '-k', 'test_broadcast_arrays or test_broadcast_arrays_subok_false or test_broadcast_to or test_cartesian or test_cartesian_roundtrip or test_concatenate or test_concatenate_not_all_distribution or test_convert or test_init or test_other_reps', 'astropy/uncertainty/tests/test_containers.py', 'astropy/uncertainty/tests/test_functions.py']))
