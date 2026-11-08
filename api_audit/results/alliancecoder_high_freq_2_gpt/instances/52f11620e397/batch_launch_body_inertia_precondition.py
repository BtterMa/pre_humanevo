import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/batch_source/sympy-391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/batch_source/sympy-391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/batch_source/sympy-391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_convert_bodies' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/batch_source/sympy-391f1c0503cbe3ecb1f9ab3d5a7ea02976c8f2db/sympy/physics/mechanics/jointsmethod.py' and 181<=frame.f_code.co_firstlineno<=197: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/52f11620e397/runs/1792821822881822736_body_inertia_precondition/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/mechanics/tests/test_body.py', 'sympy/physics/mechanics/tests/test_jointsmethod.py', 'sympy/physics/mechanics/tests/test_kane.py'], subprocess=False, verbose=True, kw=['test_custom_rigid_body', 'test_particle_body', 'test_jointsmethod', 'test_jointmethod_duplicate_coordinates_speeds', 'test_complete_simple_double_pendulum', 'test_two_dof_joints', 'test_simple_pedulum', 'test_chaos_pendulum', 'test_one_dof'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
