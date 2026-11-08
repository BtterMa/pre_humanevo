def _get_nonflat_cls(cls, kls: Optional[Type[_CosmoT]] = None) -> Optional[Type[Cosmology]]:
    """Find the corresponding non-flat class. The class' bases are searched recursively."""
    if kls is None:
        kls = cls

    matches = []
    for base in kls.__bases__:
        if hasattr(base, "is_flat") and hasattr(base, "nonflat"):
            try:
                if base.nonflat is cls or base.nonflat is kls:
                    matches.append(base.nonflat)
            except Exception:
                pass

        found = _get_nonflat_cls(cls, base)
        if found is not None:
            matches.append(found)

    if len(matches) > 1:
        raise TypeError("More than one non-flat class found at the same inheritance level.")
    return matches[0] if matches else None
