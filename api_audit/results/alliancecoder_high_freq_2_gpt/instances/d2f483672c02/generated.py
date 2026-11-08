def _minimize(residual_function, guess, bounds, xtol):
    """Optimize parameters using the Powell method."""

    result = optimize.minimize(
        residual_function,
        guess,
        method='Powell',
        bounds=bounds,
        options={'xtol': xtol}
    )

    if not result.success:
        raise RuntimeError(
            "Optimization with Powell method failed: {}".format(result.message)
        )

    return result.x
