import sys, json, atexit, os, threading, resource
resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f4121d0ef1d/batch_source/sympy-5584e6775be2d325c0773d347568ed6553e24cd5/src')
sys.path.insert(0, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f4121d0ef1d/batch_source/sympy-5584e6775be2d325c0773d347568ed6553e24cd5')
sys.path.insert(1, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f4121d0ef1d/batch_source/sympy-5584e6775be2d325c0773d347568ed6553e24cd5/tests')
sys.path.insert(2, '/home/betterman/projects/evaluation_gxy/evaluation/api_audit/scripts')
counts={"target_calls":0}
def profile(frame,event,arg):
    if event=="call" and frame.f_code.co_name=='_process_summations' and os.path.realpath(frame.f_code.co_filename)=='/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f4121d0ef1d/batch_source/sympy-5584e6775be2d325c0773d347568ed6553e24cd5/sympy/plotting/plot.py' and 60<=frame.f_code.co_firstlineno<=84: counts["target_calls"]+=1
def save():
    sys.setprofile(None)
    from pathlib import Path
    Path('/home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/alliancecoder_high_freq_2_gpt/instances/0f4121d0ef1d/runs/1792820472167843139_generated/coverage.json').write_text(json.dumps(counts))
atexit.register(save)
sys.setprofile(profile)
threading.setprofile(profile)
import sympy
result=sympy.test(*['sympy/plotting/tests/test_plot.py', 'sympy/plotting/tests/test_series.py'], subprocess=False, verbose=True, kw=['test_plot_and_save_1', 'test_plot_and_save_2', 'test_plot_and_save_3', 'test_plot_and_save_4', 'test_plot_and_save_5', 'test_plot_and_save_6', 'test_plotgrid_and_save', 'test_append_issue_7140', 'test_issue_15265', 'test_issue_17405', 'test_logplot_PR_16796', 'test_issue_16572', 'test_issue_11865', 'test_issue_11461', 'test_issue_11764', 'test_issue_13516', 'test_plot_limits', 'test_plot3d_parametric_line_limits', 'test_plot_size', 'test_deprecated_get_segments', 'test_generic_data_series', 'test_adaptive', 'test_detect_poles', 'test_number_discretization_points', 'test_list2dseries', 'test_interactive_vs_noninteractive', 'test_lin_log_scale', 'test_rendering_kw', 'test_data_shape', 'test_only_integers', 'test_is_point_is_filled', 'test_is_filled_2d', 'test_steps', 'test_interactive_data', 'test_list2dseries_interactive', 'test_mpmath', 'test_str', 'test_use_cm', 'test_surface_use_cm', 'test_sums', 'test_apply_transforms', 'test_series_labels', 'test_is_polar_2d_parametric', 'test_is_polar_3d', 'test_color_func', 'test_color_func_scalar_val', 'test_color_func_expression', 'test_line_surface_color', 'test_complex_adaptive_false', 'test_expr_is_lambda_function', 'test_show_in_legend_lines', 'test_particular_case_1_with_adaptive_true', 'test_particular_case_1_with_adaptive_false', 'test_complex_params_number_eval', 'test_complex_range_line_plot_1', 'test_complex_range_line_plot_2', 'test_force_real_eval', 'test_contour_series_show_clabels', 'test_LineOver1DRangeSeries_complex_range', 'test_symbolic_plotting_ranges', 'test_exclude_points', 'test_unwrap'])
sys.exit((0 if result else 1) if isinstance(result,bool) else int(result))
