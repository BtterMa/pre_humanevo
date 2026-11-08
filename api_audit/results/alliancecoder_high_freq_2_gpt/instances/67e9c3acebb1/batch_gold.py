def _primitive_root_prime_power_iter(p, e):
    """
    Generates the primitive roots of ``p**e``

    Let g be the primitive root of p.
    If pow(g,p-1,p**2)!=1, then g is primitive root of p**e.

    Parameters
    ==========

    p : odd prime
    e : positive integer

    Examples
    ========

    >>> from sympy.ntheory.residue_ntheory import _primitive_root_prime_power_iter
    >>> sorted(_primitive_root_prime_power_iter(5, 2))
    [2, 3, 8, 12, 13, 17, 22, 23]

    """
    p2 = p**2
    if e == 1:
        yield from _primitive_root_prime_iter(p)
    else:
        for g in _primitive_root_prime_iter(p):
            t = (g - mod_inverse(pow(g, p - 2, p2), p2)) % p2
            for k in range(0, p2, p):
                if k != t:
                    yield from (g + k + m for m in range(0, p**e, p2))
