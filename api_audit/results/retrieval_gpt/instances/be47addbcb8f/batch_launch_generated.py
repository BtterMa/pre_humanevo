import sys, json, atexit, os
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_get_support' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_source/seaborn-bf4695466d742f301f361b8d0c8168c5c4bdf889/seaborn/_stats/density.py' and 122<=frame.f_code.co_firstlineno<=184: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/be47addbcb8f/batch_generated_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'tests/_stats/test_counting.py::TestHist::test_common_norm_warning', 'tests/_stats/test_counting.py::TestHist::test_common_bins_warning', 'tests/_stats/test_density.py::TestKDE::test_columns', 'tests/_stats/test_density.py::TestKDE::test_gridsize', 'tests/_stats/test_density.py::TestKDE::test_cut', 'tests/_stats/test_density.py::TestKDE::test_common_grid', 'tests/_stats/test_density.py::TestKDE::test_common_norm', 'tests/_stats/test_density.py::TestKDE::test_common_norm_variables', 'tests/_stats/test_density.py::TestKDE::test_common_input_checks', 'tests/_stats/test_density.py::TestKDE::test_bw_adjust', 'tests/_stats/test_density.py::TestKDE::test_bw_method_scalar', 'tests/_stats/test_density.py::TestKDE::test_cumulative', 'tests/_stats/test_density.py::TestKDE::test_cumulative_requires_scipy', 'tests/_stats/test_density.py::TestKDE::test_singular', 'tests/_stats/test_density.py::TestKDE::test_missing']))
