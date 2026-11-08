import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='resolve_field_instance' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6c658ee83fb7/batch_source/marshmallow-232520d2d42f03d07161d89fbce997a08246ce4f/marshmallow/utils.py' and 408<=frame.f_code.co_firstlineno<=416: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/6c658ee83fb7/runs/1792820166542785074_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', '-k', 'test_bad_list_field or test_bad_tuple_field or test_datetime_int_tuple_field_deserialization or test_datetime_integer_tuple_field or test_tuple_field_deserialize_invalid_item or test_tuple_field_deserialize_invalid_length or test_tuple_field_deserialize_multiple_invalid_items or test_tuple_field_deserialize_none_to_none or test_tuple_field_deserialize_value_that_is_not_a_collection or test_tuple_field_inner_parent_and_name or test_tuple_field_inner_root or test_tuple_field_respect_inner_attribute or test_tuple_field_serialize_none_returns_none or test_tuple_field_with_error', 'tests/test_deserialization.py', 'tests/test_fields.py', 'tests/test_serialization.py']))
