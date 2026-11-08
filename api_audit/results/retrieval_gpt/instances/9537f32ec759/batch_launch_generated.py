import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9537f32ec759/batch_source/marshmallow-324766619c885965c9f850c4034efe1855d28b3c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9537f32ec759/batch_source/marshmallow-324766619c885965c9f850c4034efe1855d28b3c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9537f32ec759/batch_source/marshmallow-324766619c885965c9f850c4034efe1855d28b3c/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_serialize' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9537f32ec759/batch_source/marshmallow-324766619c885965c9f850c4034efe1855d28b3c/src/marshmallow/fields.py' and 1739<=frame.f_code.co_firstlineno<=1744: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/9537f32ec759/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'tests/test_deserialization.py::TestFieldDeserialization::test_ipinterface_field_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_invalid_ipinterface_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_ipv4interface_field_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_invalid_ipv4interface_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_ipv6interface_field_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_invalid_ipv6interface_deserialization', 'tests/test_serialization.py::TestFieldSerialization::test_ip_interface_field', 'tests/test_serialization.py::TestFieldSerialization::test_ipv4_interface_field', 'tests/test_serialization.py::TestFieldSerialization::test_ipv6_interface_field']))
