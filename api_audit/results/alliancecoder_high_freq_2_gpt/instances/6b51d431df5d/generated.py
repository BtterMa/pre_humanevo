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
        If True, then sub-classes will be passed through, otherwise the returned
        arrays will be forced to be a base-class array (default is True).

    Returns
    -------
    tuple
        A tuple of input arrays broadcast to the same shape.
    """
    arrays = np.broadcast_arrays(*args, subok=subok)
    return tuple(
        a
        if not isinstance(a, Distribution)
        else a.__class__(a.distribution, copy=False)
        if subok
        else NdarrayDistribution(a.distribution, copy=False)
        for a in arrays
    )
