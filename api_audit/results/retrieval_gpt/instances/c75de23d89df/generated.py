def plot_contour(*args, **kwargs):
    """Draws contour plot of a function.

    Parameters:
        *args : tuple
            Variable-length argument list.

        **kwargs : dict
            A dictionary containing optional keyword arguments.

    Raises:
        ValueError
            If the number of free symbols in the expression is more than two.

    Returns:
        Plot
            A Plot object representing the contour plot.
    """
    args = list(map(sympify, args))
    show = kwargs.pop('show', True)

    for a in args:
        if hasattr(a, "free_symbols") and len(a.free_symbols) > 2:
            raise ValueError("The expression for contour plot must have at most two free symbols.")

    plot_expr = check_arguments(args, 1, 2)
    series = [ContourSeries(*arg, **kwargs) for arg in plot_expr]
    plots = Plot(*series, **kwargs)

    if show:
        plots.show()
    return plots
