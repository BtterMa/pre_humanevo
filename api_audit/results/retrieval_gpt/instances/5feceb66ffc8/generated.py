def _get_nonflat_cls(cls, kls: Optional[Type[_CosmoT]] = None) -> Optional[Type[Cosmology]]:
    """Find the corresponding non-flat class. The class' bases are searched recursively.

    Parameters
    ----------
    cls : type
        The class whose non-flat class is being searched.
    kls : type, optional
        If `None` (default), the search is performed on `cls`; otherwise, it
        searches the specified class.

    Raises
    ------
    TypeError
        If more than one non-flat class is found at the same level of the inheritance.

    Returns
    -------
    type or None
        The non-flat class found or None if no such class is found.
    """
    target = cls if kls is None else kls

    # direct hit: class itself is a non-flat cosmology class
    if isinstance(target, type) and issubclass(target, Cosmology):
        if not getattr(target, "_flat", False):
            return target

    bases = getattr(target, "__bases__", ())
    if not bases:
        return None

    matches = []
    for base in bases:
        # skip non-cosmology branches quickly when possible
        if not isinstance(base, type):
            continue
        if base is object:
            continue

        found = _get_nonflat_cls(cls, base)
        if found is not None:
            matches.append(found)

    # de-duplicate while preserving order
    unique_matches = []
    for m in matches:
        if m not in unique_matches:
            unique_matches.append(m)

    if len(unique_matches) > 1:
        raise TypeError(
            "More than one non-flat class found at the same inheritance level: "
            f"{tuple(unique_matches)}"
        )
    return unique_matches[0] if unique_matches else None
