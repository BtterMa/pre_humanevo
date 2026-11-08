def get_segments(x, y, z=None):
    import numpy as np

    if z is None:
        points = np.array([x, y], dtype=float).T.reshape(-1, 1, 2)
    else:
        points = np.array([x, y, z], dtype=float).T.reshape(-1, 1, 3)
    return np.concatenate([points[:-1], points[1:]], axis=1)
