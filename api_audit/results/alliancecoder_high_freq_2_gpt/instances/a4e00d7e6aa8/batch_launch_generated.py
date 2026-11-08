import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a4e00d7e6aa8/batch_source/sympy-73484029c5f8a02da1a6f91419f39c6ed4cfdf57/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a4e00d7e6aa8/batch_source/sympy-73484029c5f8a02da1a6f91419f39c6ed4cfdf57')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a4e00d7e6aa8/batch_source/sympy-73484029c5f8a02da1a6f91419f39c6ed4cfdf57/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_build_line_series' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a4e00d7e6aa8/batch_source/sympy-73484029c5f8a02da1a6f91419f39c6ed4cfdf57/sympy/plotting/plot.py' and 107<=frame.f_code.co_firstlineno<=120: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a4e00d7e6aa8/runs/1792820362702839271_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/plotting/tests/test_plot.py', 'sympy/plotting/tests/test_utils.py'], subprocess=False, verbose=True, kw=['test_plot_arguments', 'test_plot_parametric_arguments', 'test_plot3d_parametric_line_arguments', 'test_plot3d_plot_contour_arguments', 'test_plot3d_parametric_surface_arguments', 'test_plot_sympify', 'test_create_ranges', 'test_extract_solution'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
