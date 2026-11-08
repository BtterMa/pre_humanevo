def _minimize(residual_function, guess, bounds, xtol):
    if xtol is not None:
        options = {'xtol': xtol}
    else:
        options = None
    with np.errstate(invalid='ignore'):
        optimize_result = minimize(residual_function, guess, method="powell",
                                   bounds=bounds, options=options)

    if not optimize_result.success:
        try:
            message = "Optimizer exited unsuccessfully:" \
                      + optimize_result.message
        except AttributeError:
            message = "Optimizer exited unsuccessfully: \
                       No message explaining the failure was returned. \
                       If you would like to see this message, please \
                       update your scipy version (try version 1.8.0 \
                       or beyond)."
        raise RuntimeError(message)

    return optimize_result
