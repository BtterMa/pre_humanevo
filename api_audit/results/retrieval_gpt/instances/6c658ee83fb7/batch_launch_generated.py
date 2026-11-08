import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='resolve_field_instance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/marshmallow/utils.py' and 408<=frame.f_code.co_firstlineno<=431: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/6c658ee83fb7/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'tests/test_deserialization.py::TestDeserializingNone::test_tuple_field_deserialize_none_to_none', 'tests/test_deserialization.py::TestFieldDeserialization::test_datetime_int_tuple_field_deserialization', 'tests/test_deserialization.py::TestFieldDeserialization::test_tuple_field_deserialize_invalid_item', 'tests/test_deserialization.py::TestFieldDeserialization::test_tuple_field_deserialize_multiple_invalid_items', 'tests/test_deserialization.py::TestFieldDeserialization::test_tuple_field_deserialize_value_that_is_not_a_collection', 'tests/test_deserialization.py::TestFieldDeserialization::test_tuple_field_deserialize_invalid_length', 'tests/test_fields.py::TestParentAndName::test_tuple_field_inner_parent_and_name', 'tests/test_fields.py::TestParentAndName::test_tuple_field_inner_root', 'tests/test_serialization.py::TestFieldSerialization::test_bad_list_field', 'tests/test_serialization.py::TestFieldSerialization::test_datetime_integer_tuple_field', 'tests/test_serialization.py::TestFieldSerialization::test_tuple_field_with_error', 'tests/test_serialization.py::TestFieldSerialization::test_tuple_field_serialize_none_returns_none', 'tests/test_serialization.py::TestFieldSerialization::test_tuple_field_respect_inner_attribute', 'tests/test_serialization.py::TestFieldSerialization::test_bad_tuple_field']))
