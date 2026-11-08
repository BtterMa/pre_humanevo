def _build_line_series(*args, **kwargs):
    series = []
    sum_bound = kwargs.get("sum_bound", 1000)
    for arg in args:
        expr, r, label, rendering_kw = arg
        s = LineOver1DRangeSeries(
            expr, r, label=label, rendering_kw=rendering_kw,
            **kwargs)
        s._check_fs()
        s._create_discretized_domain()
        if s.only_integers or s.steps:
            s.expr = _process_summations(s.expr, s.var, s.start, s.end, sum_bound)
        series.append(s)
    return series
