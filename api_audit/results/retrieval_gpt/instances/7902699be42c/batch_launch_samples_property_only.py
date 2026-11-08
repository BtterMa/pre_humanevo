import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_n_samples' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_source/astropy-e6ff15a68bdd7a0464f801991a616bed7d4d1207/astropy/uncertainty/function_helpers.py' and 80<=frame.f_code.co_firstlineno<=105: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/7902699be42c/batch_samples_property_only_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-p', 'pytest_doctestplus.plugin', '-p', 'pytest_remotedata.plugin', '-p', 'pytest_astropy_header.display', 'astropy/uncertainty/tests/test_containers.py::TestRepresentation::test_cartesian', 'astropy/uncertainty/tests/test_containers.py::TestRepresentation::test_cartesian_roundtrip', 'astropy/uncertainty/tests/test_containers.py::TestRepresentation::test_other_reps', 'astropy/uncertainty/tests/test_containers.py::TestRepresentationWithDifferential::test_cartesian', 'astropy/uncertainty/tests/test_containers.py::TestRepresentationWithDifferential::test_cartesian_roundtrip', 'astropy/uncertainty/tests/test_containers.py::TestRepresentationWithDifferential::test_other_reps', 'astropy/uncertainty/tests/test_containers.py::TestSkyCoord::test_init', 'astropy/uncertainty/tests/test_containers.py::TestSkyCoord::test_convert', 'astropy/uncertainty/tests/test_functions.py::TestConcatenation::test_concatenate', 'astropy/uncertainty/tests/test_functions.py::TestConcatenation::test_concatenate_not_all_distribution', 'astropy/uncertainty/tests/test_functions.py::TestBroadcast::test_broadcast_to', 'astropy/uncertainty/tests/test_functions.py::TestBroadcast::test_broadcast_arrays', 'astropy/uncertainty/tests/test_functions.py::TestBroadcast::test_broadcast_arrays_subok_false']))
