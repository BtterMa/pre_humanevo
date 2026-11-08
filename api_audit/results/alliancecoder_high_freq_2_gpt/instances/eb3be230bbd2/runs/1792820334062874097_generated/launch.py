import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/batch_source/sympy-19ed9ef7c0eb8a6e135ef66289c0cb896d800dee/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/batch_source/sympy-19ed9ef7c0eb8a6e135ef66289c0cb896d800dee')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/batch_source/sympy-19ed9ef7c0eb8a6e135ef66289c0cb896d800dee/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='is_nilpotent_number' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/batch_source/sympy-19ed9ef7c0eb8a6e135ef66289c0cb896d800dee/sympy/combinatorics/group_numbers.py' and 5<=frame.f_code.co_firstlineno<=64: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/eb3be230bbd2/runs/1792820334062874097_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/combinatorics/tests/test_group_numbers.py'], subprocess=False, verbose=True, kw=['test_is_nilpotent_number', 'test_is_abelian_number', 'test_is_cyclic_number'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
