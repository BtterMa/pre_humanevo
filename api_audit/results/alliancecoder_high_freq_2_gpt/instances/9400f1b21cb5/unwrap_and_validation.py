def _parse_format(cosmo: Any, format: _FormatType, /,) -> Cosmology:
    """Parse Cosmology-like input into Cosmologies, given a format hint."""
    if isinstance(cosmo, _CosmologyWrapper):
        cosmo = cosmo.wrapped
    if isinstance(cosmo, Cosmology):
        if format in _COSMO_AOK:
            return cosmo
        allowed = '/'.join(map(str, _COSMO_AOK))
        raise ValueError(f"for parsing a Cosmology, 'format' must be {allowed}, not {format}")

    if format == False_:
        raise TypeError(f"if 'format' is False, arguments must be a Cosmology, not {cosmo}")

    if format == True_:
        format = None

    return Cosmology.from_format(cosmo, format=format)
