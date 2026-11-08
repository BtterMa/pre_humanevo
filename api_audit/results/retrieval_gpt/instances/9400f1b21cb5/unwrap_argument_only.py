def _parse_format(cosmo: Any, format: _FormatType, /,) -> Cosmology:
    """Parse Cosmology-like input into Cosmologies, given a format hint."""
    if isinstance(cosmo, _CosmologyWrapper):
        cosmo = cosmo.wrapped

    if isinstance(cosmo, Cosmology):
        if format not in (None, True):
            raise TypeError("If cosmo is a Cosmology, format must be None or True.")
        return cosmo

    if format is False:
        raise TypeError("If cosmo is not a Cosmology, format cannot be False.")

    fmt = None if format is True else format
    return Cosmology.from_format(cosmo, format=fmt)
