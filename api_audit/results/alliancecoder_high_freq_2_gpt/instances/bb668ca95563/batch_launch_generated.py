import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bb668ca95563/batch_source/sympy-e9f44d0b4497650df2f2f62c39fd1ebc940456fc/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bb668ca95563/batch_source/sympy-e9f44d0b4497650df2f2f62c39fd1ebc940456fc')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bb668ca95563/batch_source/sympy-e9f44d0b4497650df2f2f62c39fd1ebc940456fc/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_eval_rewrite_as_Union' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bb668ca95563/batch_source/sympy-e9f44d0b4497650df2f2f62c39fd1ebc940456fc/sympy/sets/sets.py' and 2091<=frame.f_code.co_firstlineno<=2097: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bb668ca95563/runs/1792820219368113779_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py', 'sympy/sets/tests/test_sets.py'], subprocess=False, verbose=True, kw=['test_sympy__sets__sets__DisjointUnion', 'test_is_finiteset', 'test_complement', 'test_SymmetricDifference', 'test_DisjointUnion', 'test_DisjointUnion_is_empty', 'test_DisjointUnion_is_iterable', 'test_DisjointUnion_contains', 'test_DisjointUnion_iter', 'test_DisjointUnion_len'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
