import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/batch_source/sympy-5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/batch_source/sympy-5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/batch_source/sympy-5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='ddm_irref_den' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/batch_source/sympy-5d1e0562744836f9a9f83dbdf9f3f2c0f3be2365/sympy/polys/matrices/dense.py' and 238<=frame.f_code.co_firstlineno<=303: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/5966abd0cbfc/runs/1792820424573952782_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/matrices/tests/test_domainmatrix.py', 'sympy/polys/matrices/tests/test_domainscalar.py', 'sympy/polys/matrices/tests/test_inverse.py', 'sympy/polys/matrices/tests/test_rref.py'], subprocess=False, verbose=True, kw=['test_DomainMatrix_eval_poly', 'test_DomainMatrix_eval_poly_mul', 'test_DomainMatrix_solve_den', 'test_DomainMatrix_solve_den_charpoly', 'test_DomainMatrix_solve_den_charpoly_check', 'test_DomainMatrix_solve_den_errors', 'test_DomainMatrix_solve_den_rref_underdetermined', 'test_DomainMatrix_adj_poly_det', 'test_DomainMatrix_inv_den', 'test_DomainMatrix_adjugate', 'test_DomainMatrix_adj_det', 'test_DomainMatrix_truediv', 'test_DomainScalar_neg', 'test_Matrix_inv', 'test_dm_inv_den', 'test_dm_inv', 'test_ddm_inv', 'test_sdm_inv', 'test_dense_ddm_iinv', 'test_Matrix_adjugate', 'test_dm_adj_det', 'test_Matrix_rref', 'test_dm_rref_den', 'test_ddm_rref_den', 'test_sdm_rref_den', 'test_ddm_dense_irref_den', 'test_dm_rref', 'test_ddm_rref', 'test_sdm_rref', 'test_dense_ddm_irref', 'test_sparse_sdm_rref'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
