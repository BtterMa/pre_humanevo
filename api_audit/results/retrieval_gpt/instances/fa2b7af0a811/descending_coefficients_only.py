def dup_bernoulli(n, K):
    """Low-level implementation of Bernoulli polynomials."""
    B = [[K.one]]

    if n == 0:
        return B[0]

    for m in range(1, n + 1):
        s = [K.zero] * (m + 1)
        s[m] = K.one

        for k in range(m):
            c = binom(m + 1, k) if 'binom' in globals() else None
            if c is None:
                from sympy import binomial as binom
                c = binom(m + 1, k)

            bk = B[k]
            for i, a in enumerate(bk):
                s[i] -= c * a / K(m + 1)

        B.append(s)

    return list(reversed(B[n]))
