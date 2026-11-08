def _build_line_series(*args, **kwargs):
    """Loop over the provided arguments and create the necessary line series.

    Parameters:
    *args : tuple
        The arguments to loop over. Each argument should contain the expression,
        range, label, and rendering keywords.
    **kwargs : dict
        Additional keyword arguments.

    Returns
    -------
    list
        A list containing the line series created from the provided arguments.
    """
    series = []

    for arg in args:
        if arg is None:
            continue
        if isinstance(arg, dict):
            data = dict(arg)
            series.append(LineSeries(**data))
            continue

        if not isinstance(arg, (list, tuple)):
            arg = [arg]

        for item in arg:
            if item is None:
                continue
            if isinstance(item, dict):
                data = dict(item)
                data.update(kwargs)
                series.append(LineSeries(**data))
            elif isinstance(item, (list, tuple)):
                series.append(LineSeries(*item, **kwargs))
            else:
                series.append(LineSeries(item, **kwargs))

    return series
