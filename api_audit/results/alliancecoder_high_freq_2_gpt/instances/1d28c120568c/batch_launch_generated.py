import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/batch_source/sphinx-79d8e4eb3470d2aa804ba75eb418872c4fd21ede/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/batch_source/sphinx-79d8e4eb3470d2aa804ba75eb418872c4fd21ede')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/batch_source/sphinx-79d8e4eb3470d2aa804ba75eb418872c4fd21ede/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='code_role' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/batch_source/sphinx-79d8e4eb3470d2aa804ba75eb418872c4fd21ede/sphinx/roles.py' and 363<=frame.f_code.co_firstlineno<=384: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1d28c120568c/runs/1792820195415751000_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_html_code_role or test_latex_code_role', 'tests/test_build_html.py', 'tests/test_build_latex.py']))
