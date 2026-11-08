def _filter_non_finite(self, x, y, z=None):
    import numpy as np

    finite = np.isfinite(x) & np.isfinite(y)
    if z is not None:
        finite &= np.isfinite(z)
        return x[finite], y[finite], z[finite]
    return x[finite], y[finite]
