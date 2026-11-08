import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1da51b8d8ff9/batch_source/django-fdc3d9dcaf87fb0a1350154561053faa331c3b69/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1da51b8d8ff9/batch_source/django-fdc3d9dcaf87fb0a1350154561053faa331c3b69')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1da51b8d8ff9/batch_source/django-fdc3d9dcaf87fb0a1350154561053faa331c3b69/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='process_request' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1da51b8d8ff9/batch_source/django-fdc3d9dcaf87fb0a1350154561053faa331c3b69/django/contrib/admin/views/autocomplete.py' and 48<=frame.f_code.co_firstlineno<=92: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/1da51b8d8ff9/runs/1792820126745324835_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_success', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_custom_to_field', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_field_does_not_exist', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_field_no_related_field', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_field_does_not_allowed', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_limit_choices_to', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_must_be_logged_in', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_has_view_or_change_permission_required', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_search_use_distinct', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_missing_search_fields', 'admin_views.test_autocomplete_view.AutocompleteJsonViewTests.test_get_paginator', 'admin_widgets.test_autocomplete_widget.AutocompleteMixinTests.test_build_attrs', 'admin_widgets.test_autocomplete_widget.AutocompleteMixinTests.test_get_url', 'admin_widgets.test_autocomplete_widget.AutocompleteMixinTests.test_render_options', 'admin_widgets.tests.ForeignKeyRawIdWidgetTest.test_render', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
