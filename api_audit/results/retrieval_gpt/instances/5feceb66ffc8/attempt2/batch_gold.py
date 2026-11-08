def _get_nonflat_cls(cls, kls: Optional[Type[_CosmoT]]=None) -> Optional[Type[Cosmology]]:
    """Find the corresponding non-flat class.

    The class' bases are searched recursively.

    Parameters
    ----------
    kls : :class:`astropy.cosmology.Cosmology` class or None, optional
        If `None` (default) this class is searched instead of `kls`.

    Raises
    ------
    TypeError
        If more than one non-flat class is found at the same level of the
        inheritance. This is similar to the error normally raised by Python
        for an inconsistent method resolution order.

    Returns
    -------
    type
        A :class:`Cosmology` subclass this class inherits from that is not a
        :class:`FlatCosmologyMixin` subclass.
    """
    _kls = cls if kls is None else kls

    # Find non-flat classes
    nonflat: Set[Type[Cosmology]]
    nonflat = {b for b in _kls.__bases__
               if issubclass(b, Cosmology) and not issubclass(b, FlatCosmologyMixin)}

    if not nonflat:  # e.g. subclassing FlatLambdaCDM
        nonflat = {k for b in _kls.__bases__ if (k := cls._get_nonflat_cls(b)) is not None}

    if len(nonflat) > 1:
        raise TypeError(
            f"cannot create a consistent non-flat class resolution order "
            f"for {_kls} with bases {nonflat} at the same inheritance level."
        )
    if not nonflat:  # e.g. FlatFLRWMixin(FlatCosmologyMixin)
        return None

    return nonflat.pop()
