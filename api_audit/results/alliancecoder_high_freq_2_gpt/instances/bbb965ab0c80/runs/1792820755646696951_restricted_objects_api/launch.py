import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/batch_source/django-33eecfa7405ea997669f8edb61c596c3f295c793/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/batch_source/django-33eecfa7405ea997669f8edb61c596c3f295c793')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/batch_source/django-33eecfa7405ea997669f8edb61c596c3f295c793/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='clear_restricted_objects_from_queryset' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/batch_source/django-33eecfa7405ea997669f8edb61c596c3f295c793/django/db/models/deletion.py' and 151<=frame.f_code.co_firstlineno<=154: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/bbb965ab0c80/runs/1792820755646696951_restricted_objects_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_views.tests.AdminViewDeletedObjectsTest.test_restricted', 'admin_views.tests.AdminViewDeletedObjectsTest.test_post_delete_restricted', 'delete.tests.OnDeleteTests.test_restrict', 'delete.tests.OnDeleteTests.test_restrict_path_cascade_indirect', 'delete.tests.OnDeleteTests.test_restrict_path_cascade_direct', 'delete.tests.OnDeleteTests.test_restrict_path_cascade_indirect_diamond', 'delete.tests.OnDeleteTests.test_restrict_gfk_no_fast_delete', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
