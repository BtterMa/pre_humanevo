import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/043066daf210/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/043066daf210/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/043066daf210/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_connected_components_decomposition' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/043066daf210/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/sympy/matrices/graph.py' and 40<=frame.f_code.co_firstlineno<=87: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/043066daf210/runs/1792820203742947944_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/matrices/expressions/tests/test_blockmatrix.py', 'sympy/matrices/tests/test_commonmatrix.py', 'sympy/matrices/tests/test_graph.py'], subprocess=False, verbose=True, kw=['test_BlockDiagMatrix', 'test_todok', 'test_connected_components'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
