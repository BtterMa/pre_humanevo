def cosmology_equal(cosmo1: Any, cosmo2: Any, /, *, allow_equivalent: bool = False) -> bool:
    """Return element-wise equality check on the cosmologies."""
    try:
        if allow_equivalent:
            if hasattr(cosmo1, "is_equivalent"):
                return bool(cosmo1.is_equivalent(cosmo2))
            if hasattr(cosmo2, "is_equivalent"):
                return bool(cosmo2.is_equivalent(cosmo1))
        else:
            if hasattr(cosmo1, "__eq__"):
                result = cosmo1 == cosmo2
                if result is not NotImplemented:
                    return bool(result)
            if hasattr(cosmo2, "__eq__"):
                result = cosmo2 == cosmo1
                if result is not NotImplemented:
                    return bool(result)
    except Exception:
        return False

    raise TypeError("cosmologies are not equal")
