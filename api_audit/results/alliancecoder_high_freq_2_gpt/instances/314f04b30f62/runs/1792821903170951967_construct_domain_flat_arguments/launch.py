import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/batch_source/sympy-e27ef417a02e7ec61b234236b1160e054f74dd89/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/batch_source/sympy-e27ef417a02e7ec61b234236b1160e054f74dd89')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/batch_source/sympy-e27ef417a02e7ec61b234236b1160e054f74dd89/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='choose_domain' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/batch_source/sympy-e27ef417a02e7ec61b234236b1160e054f74dd89/sympy/polys/matrices/domainmatrix.py' and 437<=frame.f_code.co_firstlineno<=440: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/314f04b30f62/runs/1792821903170951967_construct_domain_flat_arguments/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/matrices/tests/test_domains.py', 'sympy/polys/matrices/tests/test_domainmatrix.py'], subprocess=False, verbose=True, kw=['test_Matrix_rep_domain', 'test_Matrix_to_DM', 'test_DomainMatrix_choose_domain', 'test_DomainMatrix_to_flat_nz', 'test_DomainMatrix_to_Matrix', 'test_DomainMatrix_flat', 'test_DomainMatrix_from_list_flat', 'test_DomainMatrix_to_dok', 'test_DomainMatrix_from_dok', 'test_DomainMatrix_clear_denoms'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
