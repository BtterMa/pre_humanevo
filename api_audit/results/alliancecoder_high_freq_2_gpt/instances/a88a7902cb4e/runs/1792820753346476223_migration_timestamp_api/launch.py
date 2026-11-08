import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a88a7902cb4e/batch_source/django-798835112d81b852efaae0e067af389c733cd1b3/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a88a7902cb4e/batch_source/django-798835112d81b852efaae0e067af389c733cd1b3')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a88a7902cb4e/batch_source/django-798835112d81b852efaae0e067af389c733cd1b3/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='suggest_name' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a88a7902cb4e/batch_source/django-798835112d81b852efaae0e067af389c733cd1b3/django/db/migrations/migration.py' and 180<=frame.f_code.co_firstlineno<=194: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/a88a7902cb4e/runs/1792820753346476223_migration_timestamp_api/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'migrations.test_autodetector.AutodetectorTests.test_arrange_for_graph_with_multiple_initial', 'migrations.test_autodetector.MigrationSuggestNameTests.test_single_operation', 'migrations.test_autodetector.MigrationSuggestNameTests.test_two_create_models', 'migrations.test_autodetector.MigrationSuggestNameTests.test_two_create_models_with_initial_true', 'migrations.test_autodetector.MigrationSuggestNameTests.test_none_name', 'migrations.test_autodetector.MigrationSuggestNameTests.test_none_name_with_initial_true', 'migrations.test_autodetector.MigrationSuggestNameTests.test_auto', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
