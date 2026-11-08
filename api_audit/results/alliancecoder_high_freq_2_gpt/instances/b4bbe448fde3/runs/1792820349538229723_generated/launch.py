import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4bbe448fde3/batch_source/sympy-77c9b6904d8ad45ac5b3c624adc5b4abcab41be5/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4bbe448fde3/batch_source/sympy-77c9b6904d8ad45ac5b3c624adc5b4abcab41be5')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4bbe448fde3/batch_source/sympy-77c9b6904d8ad45ac5b3c624adc5b4abcab41be5/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='conjugacy_class' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4bbe448fde3/batch_source/sympy-77c9b6904d8ad45ac5b3c624adc5b4abcab41be5/sympy/combinatorics/perm_groups.py' and 2570<=frame.f_code.co_firstlineno<=2574: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/b4bbe448fde3/runs/1792820349538229723_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/combinatorics/tests/test_perm_groups.py'], subprocess=False, verbose=True, kw=['test_conjugacy_class', 'test_conjugacy_classes'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
