def _filter_non_finite(self, x, y, z=None):
    """
    Filter out non-finite values in x, y, z.

    Returns
    -------
    x, y, z : ndarrays
        x, y, and z with non-finite values filtered out.
    """

    MESSAGE = "Non-Finite input data has been removed by the fitter."

    if z is None:
        mask = np.isfinite(y)
        if not np.all(mask):
            warnings.warn(MESSAGE, AstropyUserWarning)
        return x[mask], y[mask], None
    else:
        mask = np.isfinite(z)
        if not np.all(mask):
            warnings.warn(MESSAGE, AstropyUserWarning)
        return x[mask], y[mask], z[mask]
