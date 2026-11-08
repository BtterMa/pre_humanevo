import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/batch_source/sympy-a0fa401b0a3db402a4ad740f14674560aba78f19/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/batch_source/sympy-a0fa401b0a3db402a4ad740f14674560aba78f19')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/batch_source/sympy-a0fa401b0a3db402a4ad740f14674560aba78f19/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_orient_frames' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/batch_source/sympy-a0fa401b0a3db402a4ad740f14674560aba78f19/sympy/physics/mechanics/joint.py' and 1938<=frame.f_code.co_firstlineno<=1957: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/d29d53701d3c/runs/1792821869847841412_joint_rotation_type_only/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/physics/mechanics/tests/test_joint.py'], subprocess=False, verbose=True, kw=['test_spherical_joint', 'test_spherical_joint_speeds_as_derivative_terms', 'test_spherical_joint_coords', 'test_spherical_joint_orient_body', 'test_spherical_joint_orient_space'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
