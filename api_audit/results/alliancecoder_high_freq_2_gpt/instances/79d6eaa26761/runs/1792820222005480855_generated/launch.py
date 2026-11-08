import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/79d6eaa26761/batch_source/sympy-ea69b165a57ebf7b58a774a61e4c50caf5efadc1/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/79d6eaa26761/batch_source/sympy-ea69b165a57ebf7b58a774a61e4c50caf5efadc1')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/79d6eaa26761/batch_source/sympy-ea69b165a57ebf7b58a774a61e4c50caf5efadc1/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_compare_reflexive' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/79d6eaa26761/batch_source/sympy-ea69b165a57ebf7b58a774a61e4c50caf5efadc1/sympy/assumptions/relation/binrel.py' and 93<=frame.f_code.co_firstlineno<=124: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/79d6eaa26761/runs/1792820222005480855_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/core/tests/test_args.py'], subprocess=False, verbose=True, kw=['test_all_classes_are_tested', 'test_sympy__assumptions__relation__binrel__BinaryRelation', 'test_sympy__assumptions__relation__binrel__AppliedBinaryRelation'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
