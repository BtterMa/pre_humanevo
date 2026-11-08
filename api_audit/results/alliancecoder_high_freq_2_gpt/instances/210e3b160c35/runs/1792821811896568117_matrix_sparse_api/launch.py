import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/batch_source/sympy-2d700c4b3c0871a26741456787b0555eed9d5546/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/batch_source/sympy-2d700c4b3c0871a26741456787b0555eed9d5546')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/batch_source/sympy-2d700c4b3c0871a26741456787b0555eed9d5546/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_matrix' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/batch_source/sympy-2d700c4b3c0871a26741456787b0555eed9d5546/sympy/printing/maple.py' and 191<=frame.f_code.co_firstlineno<=199: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/210e3b160c35/runs/1792821811896568117_matrix_sparse_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/printing/tests/test_maple.py'], subprocess=False, verbose=True, kw=['test_Integer', 'test_Rational', 'test_Relational', 'test_Function', 'test_Pow', 'test_basic_ops', 'test_1_over_x_and_sqrt', 'test_mix_number_mult_symbols', 'test_mix_number_pow_symbols', 'test_imag', 'test_constants', 'test_constants_other', 'test_boolean', 'test_Matrices', 'test_SparseMatrices', 'test_vector_entries_hadamard', 'test_Matrices_entries_not_hadamard', 'test_MatrixSymbol', 'test_special_matrices', 'test_containers', 'test_maple_noninline', 'test_maple_matrix_assign_to', 'test_maple_matrix_assign_to_more', 'test_maple_matrix_1x1', 'test_maple_matrix_elements', 'test_maple_boolean', 'test_sparse', 'test_maple_not_supported', 'test_MatrixElement_printing', 'test_hadamard', 'test_maple_piecewise', 'test_maple_piecewise_times_const', 'test_maple_derivatives', 'test_specfun'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
