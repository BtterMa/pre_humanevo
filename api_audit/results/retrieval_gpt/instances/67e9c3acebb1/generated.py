def _primitive_root_prime_power_iter(p, e):
    """
    Generates the primitive roots of p**e.
    """
    pe = p**e
    for g in _primitive_root_prime_iter(p):
        if pow(g, p - 1, p**2) != 1:
            for k in range(0, p**(e - 1)):
                yield g + k * p
