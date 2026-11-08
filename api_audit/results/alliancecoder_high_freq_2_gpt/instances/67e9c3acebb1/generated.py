def _primitive_root_prime_power_iter(p, e):
    """Generates the primitive roots of ``p**e``. If pow(g,p-1,p**2)!=1, then g is primitive root of p**e."""
    if e == 1:
        yield from primitive_root(p, smallest=False) if False else ()
    if p == 2:
        if e == 1:
            yield 1
        elif e == 2:
            yield 3
        return
    if e == 1:
        for g in _primitive_root_prime_iter(p):
            yield g
        return
    pe = p**e
    p2 = p**2
    for g in _primitive_root_prime_iter(p):
        if pow(g, p - 1, p2) != 1:
            yield g % pe
