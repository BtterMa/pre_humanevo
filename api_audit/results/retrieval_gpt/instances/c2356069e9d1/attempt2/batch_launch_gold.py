import sys, json, atexit, os, threading
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/tests')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='write_html_table' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/batch_source/astropy-c660b079b6472920662ca4a0c731751a0342448c/astropy/cosmology/io/html.py' and 95<=frame.f_code.co_firstlineno<=157: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/c2356069e9d1/batch_gold_coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import pytest
sys.exit(pytest.main(['-q', '-rA', '--tb=short', '-o', 'addopts=', 'astropy/cosmology/io/tests/test_.py::test_expected_readwrite_io', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_to_html_table_bad_index', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_to_html_table_failed_cls', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_to_html_table_cls', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_readwrite_html_table_instance', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_rename_html_table_columns', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_readwrite_html_subclass_partial_info', 'astropy/cosmology/io/tests/test_html.py::ReadWriteHTMLTestMixin::test_readwrite_html_mutlirow', 'astropy/cosmology/io/tests/test_html.py::TestReadWriteHTML::test_rename_direct_html_table_columns', 'astropy/cosmology/tests/test_connect.py::ReadWriteTestMixin::test_readwrite_complete_info', 'astropy/cosmology/tests/test_connect.py::ReadWriteTestMixin::test_readwrite_from_subclass_complete_info', 'astropy/cosmology/tests/test_connect.py::TestCosmologyReadWrite::test_write_methods_have_explicit_kwarg_overwrite', 'astropy/cosmology/tests/test_connect.py::TestCosmologyReadWrite::test_readwrite_reader_class_mismatch']))
