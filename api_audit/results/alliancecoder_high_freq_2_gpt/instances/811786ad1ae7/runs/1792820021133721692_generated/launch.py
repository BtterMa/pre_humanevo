import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/batch_source/django-25706d728536fea88e12f62856de7c4b569ae282/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/batch_source/django-25706d728536fea88e12f62856de7c4b569ae282')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/batch_source/django-25706d728536fea88e12f62856de7c4b569ae282/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='__new__' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/batch_source/django-25706d728536fea88e12f62856de7c4b569ae282/django/db/models/enums.py' and 11<=frame.f_code.co_firstlineno<=22: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/811786ad1ae7/runs/1792820021133721692_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'migrations.test_writer.WriterTests.test_serialize_choices', 'model_enums.tests.ChoicesTests.test_integerchoices', 'model_enums.tests.ChoicesTests.test_integerchoices_auto_label', 'model_enums.tests.ChoicesTests.test_integerchoices_empty_label', 'model_enums.tests.ChoicesTests.test_integerchoices_functional_api', 'model_enums.tests.ChoicesTests.test_integerchoices_containment', 'model_enums.tests.ChoicesTests.test_textchoices', 'model_enums.tests.ChoicesTests.test_textchoices_auto_label', 'model_enums.tests.ChoicesTests.test_textchoices_empty_label', 'model_enums.tests.ChoicesTests.test_textchoices_functional_api', 'model_enums.tests.ChoicesTests.test_textchoices_containment', 'model_enums.tests.ChoicesTests.test_textchoices_blank_value', 'model_enums.tests.ChoicesTests.test_invalid_definition', 'model_enums.tests.CustomChoicesTests.test_labels_valid', 'model_enums.tests.CustomChoicesTests.test_bool_unsupported', 'model_enums.tests.CustomChoicesTests.test_timezone_unsupported', 'model_enums.tests.CustomChoicesTests.test_uuid_unsupported', 'model_fields.test_charfield.TestCharField.test_assignment_from_choice_enum', 'model_fields.test_charfield.ValidationTests.test_enum_choices_cleans_valid_string', 'model_fields.test_charfield.ValidationTests.test_enum_choices_invalid_input', 'model_fields.test_integerfield.ValidationTests.test_enum_choices_cleans_valid_string', 'model_fields.test_integerfield.ValidationTests.test_enum_choices_invalid_input', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
