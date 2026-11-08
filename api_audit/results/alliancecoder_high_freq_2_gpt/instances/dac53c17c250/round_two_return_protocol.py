def prime_decomp(p, T=None, ZK=None, dK=None, radical=None):
    if T is None and ZK is None:
        raise ValueError('At least one of T or ZK must be provided')

    if ZK is None:
        ZK, dK = round_two(T, radicals={p: radical})

    if dK is None:
        dK = ZK.discriminant()

    if dK % p != 0:
        return prime_decomp_maximal_ideal(p, T=ZK.parent.T, ZK=ZK)

    return prime_decomp_nonmaximal_ideal(p, ZK, dK=dK, radical=radical)
