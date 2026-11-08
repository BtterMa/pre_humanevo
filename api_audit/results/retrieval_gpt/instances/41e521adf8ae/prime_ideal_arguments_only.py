def _prime_decomp_maximal_ideal(I, p, ZK):
    """We have reached the case where we have a maximal (hence prime) ideal
    *I*, which we know because the quotient ``O/I`` is a field.

    Parameters
    ----------
    I : Module
        An ideal of ``O/pO``.
    p : int
        The rational prime being factored.
    ZK : Submodule
        The maximal order.

    Returns
    -------
    PrimeIdeal
        Instance representing this prime ideal.
    """
    from sympy.polys.numberfields.primes import PrimeIdeal

    if not isinstance(p, int):
        p = int(p)

    if p <= 1:
        raise ValueError("p must be a rational prime integer > 1")

    m, n = I.matrix.shape
    residue_degree = m - n
    generators = ZK.matrix * I.matrix
    gens = [ZK.parent(generators[:, j], denom=ZK.denom) for j in range(generators.shape[1])]
    alpha = _two_elt_rep(gens, ZK, p, f=residue_degree)
    return PrimeIdeal(ZK, p, alpha, residue_degree)
