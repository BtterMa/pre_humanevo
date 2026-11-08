def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool = False) -> bool:
    """Return element-wise equality check on the cosmologies."""
    from astropy.cosmology import Cosmology

    c1 = Cosmology.from_format(cosmo1)
    c2 = Cosmology.from_format(cosmo2)

    if allow_equivalent:
        return bool(c1.is_equivalent(c2))

    eq = c1.__equiv__(c2)
    if eq is NotImplemented:
        return False
    return bool(eq)
