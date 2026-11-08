def pdf(self, x):
    alpha , beta , scale_matrix = self.alpha, self.beta, self.scale_matrix
    p = scale_matrix.shape[0]
    if isinstance(x, list):
        x = ImmutableMatrix(x)
    if not isinstance(x, (MatrixBase, MatrixSymbol)):
        raise ValueError("%s should be an isinstance of Matrix "
                "or MatrixSymbol" % str(x))
    sigma_inv_x = - Inverse(scale_matrix)*x / beta
    term1 = exp(Trace(sigma_inv_x))/((beta**(p*alpha)) * multigamma(alpha, p))
    term2 = (Determinant(scale_matrix))**(-alpha)
    term3 = (Determinant(x))**(alpha - S(p + 1)/2)
    return term1 * term2 * term3
