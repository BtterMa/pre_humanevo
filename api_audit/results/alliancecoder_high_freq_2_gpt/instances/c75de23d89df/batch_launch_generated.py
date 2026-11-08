import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/batch_source/sympy-b425652464523e13ba3f52c69422b0d1170db36f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/batch_source/sympy-b425652464523e13ba3f52c69422b0d1170db36f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/batch_source/sympy-b425652464523e13ba3f52c69422b0d1170db36f/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='plot_contour' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/batch_source/sympy-b425652464523e13ba3f52c69422b0d1170db36f/sympy/plotting/plot.py' and 1734<=frame.f_code.co_firstlineno<=1766: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/c75de23d89df/runs/1792820808050340661_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/plotting/tests/test_plot.py'], subprocess=False, verbose=True, kw=[])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
