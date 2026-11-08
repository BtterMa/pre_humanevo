def is_isomorphism_possible(a, b):
    """Returns `True` if there is a chance for isomorphism."""
    mp_a = a.minpoly
    mp_b = b.minpoly

    # A necessary condition: same degree of minimal polynomial.
    if mp_a.degree() != mp_b.degree():
        return False

    # A stronger quick check used before attempting explicit construction.
    if mp_a.discriminant() != mp_b.discriminant():
        return False

    return True
