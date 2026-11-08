import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7f2253d7e228/batch_source/django-181f492ad021aeb43105aa9d38106ad7baf00211/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7f2253d7e228/batch_source/django-181f492ad021aeb43105aa9d38106ad7baf00211')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7f2253d7e228/batch_source/django-181f492ad021aeb43105aa9d38106ad7baf00211/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_handle_empty_point' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7f2253d7e228/batch_source/django-181f492ad021aeb43105aa9d38106ad7baf00211/django/contrib/gis/geos/prototypes/io.py' and 229<=frame.f_code.co_firstlineno<=237: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/7f2253d7e228/runs/1792820080488269873_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'gis_tests.geoapp.tests.GeoModelTest.test_empty_geometries', 'gis_tests.geos_tests.test_io.GEOSIOTest.test_empty_point_wkb', 'gis_tests.geos_tests.test_io.GEOSIOTest.test_empty_polygon_wkb', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
