import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/batch_source/sympy-9547fa20eae7f8c9bf475b393e9191b36a9b748c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/batch_source/sympy-9547fa20eae7f8c9bf475b393e9191b36a9b748c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/batch_source/sympy-9547fa20eae7f8c9bf475b393e9191b36a9b748c/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='lu_solve' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/batch_source/sympy-9547fa20eae7f8c9bf475b393e9191b36a9b748c/sympy/polys/domainmatrix.py' and 177<=frame.f_code.co_firstlineno<=205: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/73d3f1ba0625/runs/1792821813742255335_ddm_lu_and_check/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/polys/tests/test_domainmatrix.py'], subprocess=False, verbose=True, kw=['test_DDM_init', 'test_DDM_getsetitem', 'test_DDM_str', 'test_DDM_eq', 'test_DDM_zeros', 'test_DDM_eye', 'test_DDM_copy', 'test_DDM_add', 'test_DDM_sub', 'test_DDM_neg', 'test_DDM_mul', 'test_DDM_matmul', 'test_DDM_rref', 'test_DDM_det', 'test_DDM_inv', 'test_DDM_lu', 'test_DDM_lu_solve', 'test_DDM_charpoly', 'test_ddm_iadd', 'test_ddm_isub', 'test_ddm_ineg', 'test_ddm_imatmul', 'test_ddm_irref', 'test_ddm_idet', 'test_ddm_inv', 'test_ddm_ilu', 'test_ddm_ilu_split', 'test_ddm_ilu_solve', 'test_ddm_charpoly', 'test_DomainMatrix_init', 'test_DomainMatrix_from_ddm', 'test_DomainMatrix_from_list_sympy', 'test_DomainMatrix_eq', 'test_DomainMatrix_get_domain', 'test_DomainMatrix_convert_to', 'test_DomainMatrix_to_field', 'test_DomainMatrix_unify', 'test_DomainMatrix_to_Matrix', 'test_DomainMatrix_repr', 'test_DomainMatrix_add', 'test_DomainMatrix_sub', 'test_DomainMatrix_neg', 'test_DomainMatrix_mul', 'test_DomainMatrix_pow', 'test_DomainMatrix_rref', 'test_DomainMatrix_inv', 'test_DomainMatrix_det', 'test_DomainMatrix_lu', 'test_DomainMatrix_lu_solve', 'test_DomainMatrix_charpoly'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
