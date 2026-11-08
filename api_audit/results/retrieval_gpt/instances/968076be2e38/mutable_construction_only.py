def companion(kls, poly):
    """Returns a companion matrix of a polynomial.

    Parameters:
        kls : class
            Class containing the polynomial operations.
        poly : Poly
            The polynomial for which the companion matrix is computed.

    Raises:
        ValueError
            If `poly` is not a Poly instance, not monic, not univariate,
            or has a degree less than 1.

    Returns:
        Matrix
            The companion matrix corresponding to the input polynomial.
    """
    if not hasattr(poly, "is_univariate") or not hasattr(poly, "is_monic"):
        raise ValueError("poly must be a Poly instance")
    if not poly.is_univariate:
        raise ValueError("poly must be univariate")
    if not poly.is_monic:
        raise ValueError("poly must be monic")

    n = poly.degree()
    if n < 1:
        raise ValueError("poly degree must be at least 1")

    coeffs = poly.all_coeffs()  # [1, a_{n-1}, ..., a_0] for monic poly
    from sympy import MutableDenseMatrix
    M = MutableDenseMatrix.zeros(n)

    for i in range(1, n):
        M[i, i - 1] = 1

    for i in range(n):
        M[i, n - 1] = -coeffs[n - i]

    return kls(M)
