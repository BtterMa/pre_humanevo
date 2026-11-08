def _minimize(residual_function, guess, bounds, xtol):
    """Optimize parameters using the Powell method."""
    try:
        from scipy.optimize import minimize
    except ImportError as e:
        raise ImportError("scipy is required for _minimize.") from e

    result = minimize(
        residual_function,
        x0=guess,
        method='Powell',
        bounds=bounds,
        tol=xtol
    )

    if not result.success:
        raise RuntimeError(result.message)

    return result.x
