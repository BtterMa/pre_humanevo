def dup_bernoulli(n, K):
    """Low-level implementation of Bernoulli polynomials."""
    if n < 0:
        return []

    # Bernoulli numbers B_0 ... B_n via Akiyama-Tanigawa algorithm
    A = [K.zero]*(n + 1)
    B = [K.zero]*(n + 1)

    for m in range(n + 1):
        A[m] = K.one / K(m + 1)
        for j in range(m, 0, -1):
            A[j - 1] = K(j) * (A[j - 1] - A[j])
        B[m] = A[0]

    # B_n(x) = sum_{k=0}^n binom(n,k) B_k x^(n-k)
    # Dense univariate format in this module uses high-to-low degree order.
    from sympy.polys.densearith import dup_mul_ground, dup_add
    from sympy.polys.densetools import dup_integrate

    # Build using recurrence:
    # B_0(x)=1
    # B_m'(x)=m*B_{m-1}(x), and integral_0^1 B_m(x)dx = 0 for m>0
    p = [K.one]
    if n == 0:
        return p

    for m in range(1, n + 1):
        p = dup_mul_ground(dup_integrate(p, 1, K), K(m), K)
        # adjust constant term so that p(1)-p(0)=0, i.e. integral constraint equivalent
        # For Bernoulli polynomials this yields p(0)=B_m.
        c = B[m]
        p[-1] = c

    return p
