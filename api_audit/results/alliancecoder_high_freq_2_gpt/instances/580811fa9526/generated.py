def pdf(self, x):
    if not isinstance(x, (Matrix, MatrixSymbol)):
        raise ValueError("x must be an instance of Matrix or MatrixSymbol")

    n = self.mu.shape[0]
    nu = self.dof
    delta = ((x - self.mu).T * self.sigma.inv() * (x - self.mu))[0, 0]

    return (gamma((nu + n)/2) /
            (gamma(nu/2) * (nu*pi)**(n/2) * sqrt(self.sigma.det())) *
            (1 + delta/nu)**(-(nu + n)/2))
