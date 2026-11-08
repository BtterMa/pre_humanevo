import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/batch_source/sympy-3e8695add7a25c8d70aeba7d6137496df02863fd/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/batch_source/sympy-3e8695add7a25c8d70aeba7d6137496df02863fd')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/batch_source/sympy-3e8695add7a25c8d70aeba7d6137496df02863fd/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='do_convert' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/batch_source/sympy-3e8695add7a25c8d70aeba7d6137496df02863fd/sympy/tensor/array/expressions/conv_array_to_indexed.py' and 20<=frame.f_code.co_firstlineno<=104: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/9ae2bdd7beed/runs/1792821208508440046_array_free_indices_placeholder/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/tensor/array/expressions/tests/test_array_expressions.py', 'sympy/tensor/array/expressions/tests/test_convert_array_to_indexed.py', 'sympy/tensor/array/expressions/tests/test_convert_index_to_array.py'], subprocess=False, verbose=True, kw=['test_array_symbol_and_element', 'test_convert_array_to_indexed_main', 'test_arrayexpr_convert_array_element_to_array_expression'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
