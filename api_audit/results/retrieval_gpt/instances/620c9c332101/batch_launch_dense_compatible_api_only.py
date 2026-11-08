import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_eval_todok' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_source/sympy-63ab534ebc9bb8fa47ca80aea5a1b0eca743fb9e/sympy/matrices/common.py' and 178<=frame.f_code.co_firstlineno<=195: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/620c9c332101/batch_dense_compatible_api_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/matrices/expressions/tests/test_blockmatrix.py', 'sympy/matrices/tests/test_commonmatrix.py', 'sympy/matrices/tests/test_graph.py'], subprocess=False, verbose=True, kw=['test_BlockDiagMatrix', 'test_todok', 'test_connected_components'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
