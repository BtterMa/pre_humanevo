def companion(kls, poly):
    """Returns a companion matrix of a polynomial."""
    from sympy.polys.polytools import Poly

    if not isinstance(poly, Poly):
        raise ValueError("`poly` must be a Poly instance.")
    if not poly.is_univariate:
        raise ValueError("`poly` must be a univariate polynomial.")
    if not poly.is_monic:
        raise ValueError("`poly` must be a monic polynomial.")

    n = poly.degree()
    if n < 1:
        raise ValueError("`poly` must have degree at least 1.")

    coeffs = poly.all_coeffs()  # [1, a_{n-1}, ..., a_0]
    rows = [[0] * n for _ in range(n)]

    for i in range(1, n):
        rows[i][i - 1] = 1

    for i in range(n):
        rows[i][n - 1] = -coeffs[n - i]

    return kls(rows)
