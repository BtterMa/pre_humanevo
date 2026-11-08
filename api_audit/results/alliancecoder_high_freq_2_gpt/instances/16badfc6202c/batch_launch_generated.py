import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/batch_source/sympy-feb31ed7e161c5389bc614f51040c77c6301fcdf/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/batch_source/sympy-feb31ed7e161c5389bc614f51040c77c6301fcdf')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/batch_source/sympy-feb31ed7e161c5389bc614f51040c77c6301fcdf/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='nullspace_from_rref' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/batch_source/sympy-feb31ed7e161c5389bc614f51040c77c6301fcdf/sympy/polys/matrices/sdm.py' and 938<=frame.f_code.co_firstlineno<=977: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/16badfc6202c/runs/1792820423269792530_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/matrices/tests/test_ddm.py', 'sympy/polys/matrices/tests/test_domainmatrix.py', 'sympy/polys/matrices/tests/test_nullspace.py', 'sympy/polys/matrices/tests/test_rref.py', 'sympy/polys/matrices/tests/test_sdm.py'], subprocess=False, verbose=True, kw=['test_DDM_nullspace', 'test_DomainMatrix_cancel_denom', 'test_DomainMatrix_rref', 'test_DomainMatrix_nullspace', 'test_Matrix_nullspace', 'test_dm_dense_nullspace', 'test_dm_sparse_nullspace', 'test_ddm_nullspace', 'test_sdm_nullspace', 'test_dm_dense_nullspace_fracfree', 'test_dm_sparse_nullspace_fracfree', 'test_Matrix_rref', 'test_dm_dense_rref', 'test_dm_dense_rref_den', 'test_dm_sparse_rref', 'test_dm_sparse_rref_den', 'test_ddm_rref_den', 'test_sdm_rref_den', 'test_ddm_rref', 'test_sdm_rref', 'test_ddm_irref', 'test_ddm_irref_den', 'test_sparse_sdm_rref', 'test_sparse_sdm_rref_den', 'test_SDM_nullspace', 'test_SDM_rref'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
