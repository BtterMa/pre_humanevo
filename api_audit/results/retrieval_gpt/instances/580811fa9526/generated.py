def pdf(self, x):
    """Calculate the probability density function (PDF) for a given input value.

    Compute the probability density function (PDF) of a multivariate t-distribution
    at the given points.

    Parameters
    ----------
    x : Matrix or MatrixSymbol
        The point or points at which to evaluate the PDF.

    Raises
    ------
    ValueError
        If `x` is not an instance of Matrix or MatrixSymbol.

    Returns
    -------
    Expr
        The value of the PDF at the given point or points.
    """
    from sympy import Matrix, MatrixSymbol, pi, gamma, S, sympify

    if not isinstance(x, (Matrix, MatrixSymbol)):
        raise ValueError("x must be an instance of Matrix or MatrixSymbol")

    mu = self.mu
    sigma = self.sigma
    nu = self.nu

    if not isinstance(mu, (Matrix, MatrixSymbol)):
        mu = Matrix(mu)
    if not isinstance(sigma, (Matrix, MatrixSymbol)):
        sigma = Matrix(sigma)
    if not isinstance(x, (Matrix, MatrixSymbol)):
        x = Matrix(x)

    n = mu.rows
    if mu.cols != 1:
        raise ValueError("mean vector mu must be a column matrix")
    if x.rows != n or x.cols != 1:
        raise ValueError("x must be a column matrix with the same dimension as mu")
    if sigma.rows != n or sigma.cols != n:
        raise ValueError("scale matrix sigma must be square with dimension matching mu")

    diff = x - mu
    sigma_det = sigma.det()
    sigma_inv = sigma.inv()

    quad_form = (diff.T * sigma_inv * diff)[0, 0]
    nu = sympify(nu)

    coeff = gamma((nu + n) / 2) / (
        gamma(nu / 2) * (nu * pi) ** (S(n) / 2) * sigma_det ** S.Half
    )
    kernel = (1 + quad_form / nu) ** (-(nu + n) / 2)

    return coeff * kernel
