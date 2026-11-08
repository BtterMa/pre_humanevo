def companion(kls, poly):
    """Returns a companion matrix of a polynomial.

    Examples
    ========

    >>> from sympy import Matrix, Poly, Symbol, symbols
    >>> x = Symbol('x')
    >>> c0, c1, c2, c3, c4 = symbols('c0:5')
    >>> p = Poly(c0 + c1*x + c2*x**2 + c3*x**3 + c4*x**4 + x**5, x)
    >>> Matrix.companion(p)
    Matrix([
    [0, 0, 0, 0, -c0],
    [1, 0, 0, 0, -c1],
    [0, 1, 0, 0, -c2],
    [0, 0, 1, 0, -c3],
    [0, 0, 0, 1, -c4]])
    """
    poly = kls._sympify(poly)
    if not isinstance(poly, Poly):
        raise ValueError("{} must be a Poly instance.".format(poly))
    if not poly.is_monic:
        raise ValueError("{} must be a monic polynomial.".format(poly))
    if not poly.is_univariate:
        raise ValueError(
            "{} must be a univariate polynomial.".format(poly))

    size = poly.degree()
    if not size >= 1:
        raise ValueError(
            "{} must have degree not less than 1.".format(poly))

    coeffs = poly.all_coeffs()
    def entry(i, j):
        if j == size - 1:
            return -coeffs[-1 - i]
        elif i == j + 1:
            return kls.one
        return kls.zero
    return kls._new(size, size, entry)
