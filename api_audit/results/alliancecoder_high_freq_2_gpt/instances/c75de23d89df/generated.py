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
    from sympy.plotting.plot import check_arguments, plot_factory
    from sympy.plotting.plot_contour import ContourSeries

    # Validate/normalize arguments in the same way other plotting wrappers do.
    # Expected output elements are tuples:
    #   (expr, range_x, range_y, label, rendering_kw)
    args = check_arguments(args, 2, 2, **kwargs)

    for expr, r1, r2, label, rendering_kw in args:
        if len(expr.free_symbols) > 2:
            raise ValueError("The number of free symbols in the expression must be less than or equal to 2")

    series = [ContourSeries(*arg) for arg in args]
    plots = plot_factory(*series, **kwargs)
    return plots
