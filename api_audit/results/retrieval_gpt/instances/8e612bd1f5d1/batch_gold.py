def get_segments(x, y, z=None):
    """ Convert two list of coordinates to a list of segments to be used
    with Matplotlib's LineCollection.

    Parameters
    ==========
        x: list
            List of x-coordinates

        y: list
            List of y-coordinates

        z: list
            List of z-coordinates for a 3D line.
    """
    np = import_module('numpy')
    if z is not None:
        dim = 3
        points = (x, y, z)
    else:
        dim = 2
        points = (x, y)
    points = np.ma.array(points).T.reshape(-1, 1, dim)
    return np.ma.concatenate([points[:-1], points[1:]], axis=1)
