import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/batch_source/django-601ffb0da3a8c3900164b356c585650c00d238b0/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/batch_source/django-601ffb0da3a8c3900164b356c585650c00d238b0')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/batch_source/django-601ffb0da3a8c3900164b356c585650c00d238b0/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_validate_force_insert' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/batch_source/django-601ffb0da3a8c3900164b356c585650c00d238b0/django/db/models/base.py' and 835<=frame.f_code.co_firstlineno<=850: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/41cfc0d1f2d1/runs/1792820034417407583_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_not_bool_or_tuple', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_not_model', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_not_base', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_false', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_parent', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_with_grandparent', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_with_existing_grandparent', 'force_insert_update.tests.ForceInsertInheritanceTests.test_force_insert_diamond_mti', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
