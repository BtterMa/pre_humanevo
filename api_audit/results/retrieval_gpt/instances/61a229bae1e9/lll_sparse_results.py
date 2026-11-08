def lll_transform(self, delta=0.75):
    """
    LLL-reduced basis and transformation matrix.
    Performs the Lenstra–Lenstra–Lovász (LLL) basis reduction algorithm.

    Parameters
    ----------
    delta : float, optional
        The delta parameter for LLL reduction, controlling the size of the
        reduced basis. Defaults to 0.75.

    Returns
    -------
    tuple
        A tuple containing:
        - B : Matrix
            The LLL-reduced basis matrix.
        - T : Matrix
            The transformation matrix used in the reduction.
    """
    delta = QQ.from_sympy(_sympify(delta))
    reduced, transform = self._rep.convert_to(ZZ).rep.to_dfm_or_ddm().lll_transform(delta=delta)
    return self._fromrep(DomainMatrix.from_rep(reduced).to_sparse()), self._fromrep(DomainMatrix.from_rep(transform).to_sparse())
