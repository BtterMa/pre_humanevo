import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='formatTime' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2c7d5490e605/batch_source/pytest-fbfd4b50050080413c8faca5368b9cb9b1ac9313/src/_pytest/logging.py' and 66<=frame.f_code.co_firstlineno<=75: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/2c7d5490e605/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'testing/logging/test_reporting.py::test_without_date_format_log', 'testing/logging/test_reporting.py::test_date_format_log', 'testing/logging/test_reporting.py::test_date_format_percentf_log', 'testing/logging/test_reporting.py::test_date_format_percentf_tz_log']))
