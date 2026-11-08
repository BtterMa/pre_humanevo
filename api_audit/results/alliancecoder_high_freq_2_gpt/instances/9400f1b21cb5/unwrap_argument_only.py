def _parse_format(cosmo: Any, format: _FormatType, /,) -> Cosmology:
    """Parse Cosmology-like input into Cosmologies, given a format hint."""
    if isinstance(cosmo, _CosmologyWrapper):
        cosmo = cosmo.wrapped
    if isinstance(cosmo, Cosmology):
        if format in (True, None):
            return cosmo
        raise TypeError(
            "if 'cosmo' is a Cosmology instance, 'format' must be True or None"
        )

    if format is False:
        raise TypeError(
            "if 'cosmo' is not a Cosmology instance, 'format' cannot be False"
        )

    if format is True:
        format = None

    return Cosmology.from_format(cosmo, format=format)
