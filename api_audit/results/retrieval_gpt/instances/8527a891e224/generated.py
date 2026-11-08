def _filter_non_finite(self, x, y, z=None):
    import numpy as np

    x = np.asarray(x)
    y = np.asarray(y)

    if z is None:
        mask = np.isfinite(x) & np.isfinite(y)
        return x[mask], y[mask]

    z = np.asarray(z)
    mask = np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    return x[mask], y[mask], z[mask]
