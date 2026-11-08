import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8b940be7fb78/batch_source/django-2c716c1dc721e74ef14b2ac25e3510024c79e070/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8b940be7fb78/batch_source/django-2c716c1dc721e74ef14b2ac25e3510024c79e070')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8b940be7fb78/batch_source/django-2c716c1dc721e74ef14b2ac25e3510024c79e070/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_alter_column_type_sql' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8b940be7fb78/batch_source/django-2c716c1dc721e74ef14b2ac25e3510024c79e070/django/contrib/gis/db/backends/postgis/schema.py' and 43<=frame.f_code.co_firstlineno<=76: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/8b940be7fb78/runs/1792820117304343247_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'gis_tests.gis_migrations.test_operations.OperationTests.test_alter_geom_field_dim', 'gis_tests.gis_migrations.test_operations.NoRasterSupportTests.test_create_raster_model_on_db_without_raster_support', 'gis_tests.gis_migrations.test_operations.NoRasterSupportTests.test_add_raster_field_on_db_without_raster_support', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
