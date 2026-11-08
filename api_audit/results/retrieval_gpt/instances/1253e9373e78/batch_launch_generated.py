import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1253e9373e78/batch_source/django-600ff26a85752071da36e3a94c66dd8a77ee314a/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1253e9373e78/batch_source/django-600ff26a85752071da36e3a94c66dd8a77ee314a')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1253e9373e78/batch_source/django-600ff26a85752071da36e3a94c66dd8a77ee314a/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='get_formset_kwargs' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1253e9373e78/batch_source/django-600ff26a85752071da36e3a94c66dd8a77ee314a/django/contrib/admin/options.py' and 1949<=frame.f_code.co_firstlineno<=1964: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/1253e9373e78/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import runpy
sys.argv=['runtests.py', 'admin_views.tests.AdminViewBasicTest.test_formset_kwargs_can_be_overridden', '--settings=test_sqlite', '--parallel=1', '--verbosity=2', '--noinput']
runpy.run_path('tests/runtests.py', run_name='__main__')
