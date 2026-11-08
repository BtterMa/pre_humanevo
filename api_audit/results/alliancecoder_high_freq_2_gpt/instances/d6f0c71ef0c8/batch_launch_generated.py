import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/batch_source/pytest-739408b958f8e5a24de81e17e4cc2d4f34d93991/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/batch_source/pytest-739408b958f8e5a24de81e17e4cc2d4f34d93991')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/batch_source/pytest-739408b958f8e5a24de81e17e4cc2d4f34d93991/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_force_enable_logging' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/batch_source/pytest-739408b958f8e5a24de81e17e4cc2d4f34d93991/src/_pytest/logging.py' and 461<=frame.f_code.co_firstlineno<=475: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d6f0c71ef0c8/runs/1792820189659532329_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytester', '-k', 'test_change_disabled_level_undo or test_change_level_logging_disabled or test_change_level_undo or test_force_enable_logging_level_string or test_with_statement_logging_disabled', 'testing/logging/test_fixture.py']))
