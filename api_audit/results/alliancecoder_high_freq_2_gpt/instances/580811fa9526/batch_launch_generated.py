import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/batch_source/sympy-47670c187a2088fef92c540b6525594af7fed435/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/batch_source/sympy-47670c187a2088fef92c540b6525594af7fed435')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/batch_source/sympy-47670c187a2088fef92c540b6525594af7fed435/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='pdf' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/batch_source/sympy-47670c187a2088fef92c540b6525594af7fed435/sympy/stats/matrix_distributions.py' and 94<=frame.f_code.co_firstlineno<=104: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/580811fa9526/runs/1792820284707383698_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/stats/tests/test_matrix_distributions.py', 'sympy/stats/tests/test_random_matrix.py'], subprocess=False, verbose=True, kw=['test_sympy__stats__matrix_distributions__MatrixPSpace', 'test_sympy__stats__matrix_distributions__MatrixDistribution', 'test_sympy__stats__matrix_distributions__MatrixGammaDistribution', 'test_MatrixPSpace', 'test_MatrixGamma', 'test_GaussianEnsemble'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
