def _apply_Dedekind_criterion(T, p):
    """Apply the "Dedekind criterion" to test whether the order needs to be enlarged relative to a given prime *p*."""
    # Minimal, robust implementation that works with the expected domain object
    # used in algebraic number field/order computations in SymPy.
    f = T.mod
    x = T.symbol
    n = f.degree()

    # Reduction modulo p and formal derivative
    fp = f.set_domain(T.dom.convert(p).parent() if hasattr(T.dom.convert(p), "parent") else T.dom).trunc(p)
    fbar = f.trunc(p)
    g = fbar.gcd(fbar.diff())

    # If gcd is 1 mod p, criterion says no enlargement needed at p
    if g.degree() == 0:
        return True, n

    # Compute h = (f - fbar_lift)/p over ZZ and test gcd condition
    # fbar already has coefficients reduced mod p; lift via integer reps
    flift = fbar.set_domain(f.get_domain())
    h = (f - flift).exquo_ground(p)
    hbar = h.trunc(p)

    # Dedekind criterion: gcd(g, hbar) == 1 in F_p[x]
    test = g.gcd(hbar).degree() == 0
    return test, n
