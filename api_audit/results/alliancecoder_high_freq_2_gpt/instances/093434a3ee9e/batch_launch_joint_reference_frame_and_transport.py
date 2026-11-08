import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/batch_source/sympy-514579c655bf22e2af14f0743376ae1d7befe345/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/batch_source/sympy-514579c655bf22e2af14f0743376ae1d7befe345')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/batch_source/sympy-514579c655bf22e2af14f0743376ae1d7befe345/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_set_linear_velocity' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/batch_source/sympy-514579c655bf22e2af14f0743376ae1d7befe345/sympy/physics/mechanics/joint.py' and 1729<=frame.f_code.co_firstlineno<=1744: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/093434a3ee9e/runs/1792822272150760689_joint_reference_frame_and_transport/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/mechanics/tests/test_joint.py'], subprocess=False, verbose=True, kw=['test_planar_joint', 'test_planar_joint_advanced'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
