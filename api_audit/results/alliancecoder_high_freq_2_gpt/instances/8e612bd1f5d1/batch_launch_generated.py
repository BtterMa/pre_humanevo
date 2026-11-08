import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8e612bd1f5d1/batch_source/sympy-284db64e44124856accce4abff75d2d8990c301d/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8e612bd1f5d1/batch_source/sympy-284db64e44124856accce4abff75d2d8990c301d')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8e612bd1f5d1/batch_source/sympy-284db64e44124856accce4abff75d2d8990c301d/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_segments' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8e612bd1f5d1/batch_source/sympy-284db64e44124856accce4abff75d2d8990c301d/sympy/plotting/plot.py' and 1307<=frame.f_code.co_firstlineno<=1315: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8e612bd1f5d1/runs/1792820207993612782_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/plotting/tests/test_plot.py'], subprocess=False, verbose=True, kw=['test_issue_17405', 'test_logplot_PR_16796', 'test_issue_16572', 'test_issue_11865', 'test_issue_11461', 'test_issue_11764', 'test_issue_13516', 'test_issue_20113', 'test_custom_coloring'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
