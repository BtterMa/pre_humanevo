import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_source/sympy-69662b4fb4a9c585742da50ff33c5ba896108f23/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_source/sympy-69662b4fb4a9c585742da50ff33c5ba896108f23')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_source/sympy-69662b4fb4a9c585742da50ff33c5ba896108f23/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_parse_Function' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_source/sympy-69662b4fb4a9c585742da50ff33c5ba896108f23/sympy/parsing/mathematica.py' and 82<=frame.f_code.co_firstlineno<=134: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/684fe39f0375/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import sympy
result=sympy.test(*['sympy/parsing/tests/test_mathematica.py'], subprocess=False, verbose=True, kw=['test_mathematica', 'test_parser_mathematica_tokenizer', 'test_parser_mathematica_exp_alt'])
sys.exit(0 if result else 1)
