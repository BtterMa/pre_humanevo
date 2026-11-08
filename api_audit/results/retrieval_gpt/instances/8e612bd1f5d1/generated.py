def get_segments(x, y, z=None):
    """Converts two lists of coordinates into a list of segments to be used with Matplotlib's LineCollection."""
    import numpy as np

    x = np.asarray(x)
    y = np.asarray(y)

    if z is None:
        if len(x) < 2:
            return np.empty((0, 2, 2), dtype=x.dtype if x.dtype == y.dtype else object)
        points = np.column_stack([x, y])
        return np.stack([points[:-1], points[1:]], axis=1)

    z = np.asarray(z)
    if len(x) < 2:
        return np.empty((0, 2, 3), dtype=object)

    points = np.column_stack([x, y, z])
    return np.stack([points[:-1], points[1:]], axis=1)
