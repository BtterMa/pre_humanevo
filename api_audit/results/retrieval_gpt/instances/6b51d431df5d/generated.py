def broadcast_arrays(*args, subok=True):
    """Broadcast arrays to a common shape.

    Like `numpy.broadcast_arrays`, applied to both distributions and other data.
    Note that ``subok`` is taken to mean whether or not subclasses of the
    distribution are allowed, i.e., for ``subok=False``,
    `~astropy.uncertainty.NdarrayDistribution` instances will be returned.

    Parameters
    ----------
    args : tuple
        Input arrays.
    subok : bool, optional
        If True, then sub-classes will be passed through, otherwise the
        returned arrays will be forced to be a base-class array
        (default is True).

    Returns
    -------
    tuple
        A tuple of input arrays broadcast to the same shape.
    """
    import numpy as np

    from .core import Distribution, NdarrayDistribution

    is_distribution = [isinstance(arg, Distribution) for arg in args]
    data = [
        (arg.distribution if is_dist else arg)
        for arg, is_dist in zip(args, is_distribution)
    ]

    results = np.broadcast_arrays(*data, subok=subok)

    out = []
    for result, was_dist in zip(results, is_distribution):
        if was_dist:
            dist = Distribution(result)
            if not subok and not isinstance(dist, NdarrayDistribution):
                dist = dist.view(NdarrayDistribution)
            out.append(dist)
        else:
            out.append(result)

    return tuple(out)
