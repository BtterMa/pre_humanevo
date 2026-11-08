def linear_programming(A, B, C, D = ImmutableMatrix([0])):
    """
    When x is a column vector of variables, y is a column vector of dual variables,
    and when the objective is either:

    *) Maximizing Cx constrained to Ax <= B and x >= 0.
    *) Minimizing y^{T}B constrained to y^{T}A >= C^{T} and y >= 0.

    The method returns a triplet of solutions optimum, argmax and argmax_dual where
    optimum is the optimum solution, argmax is x and argmax_dual is y.

    Examples
    ========
    >>> from sympy.matrices.dense import Matrix
    >>> from sympy.solvers.inequalities import linear_programming
    >>> A = Matrix([[0, 1, 2], [-1, 0, -3], [2, 1, 7]])
    >>> B = Matrix([3, -2, 5])
    >>> C = Matrix([[1, 1, 5]])
    >>> D = Matrix([0])
    >>> linear_programming(A, B, C, D)
    (11/3, [0, 1/3, 2/3], [0, 2/3, 1])

    The method also works with inegers, floats and symbolic expressions (like sqrt(2)).
    >>> from sympy import sqrt
    >>> A = Matrix([[0, 1, sqrt(2)], [-1, 0, -3], [2, 1, 7]])
    >>> B = Matrix([sqrt(3), -2, 5])
    >>> C = Matrix([[1, 1, sqrt(5)]])
    >>> linear_programming(A, B, C, D)
    (3, [2, 1, 0], [0, 1, 1])
    """
    M = Matrix([[A, B], [-C, D]])
    r_orig = ['x_{}'.format(j) for j in range(M.cols - 1)]
    s_orig = ['y_{}'.format(i) for i in range(M.rows - 1)]

    r = r_orig.copy()
    s = s_orig.copy()

    M, r, s = _simplex(M, r, s)

    argmax = []
    argmin_dual = []

    for x in r_orig:
        for i, xx in enumerate(s):
            if x == xx:
                argmax.append(M[i, -1])
                break
        else:
            argmax.append(S.Zero)

    for x in s_orig:
        for i, xx in enumerate(r):
            if x == xx:
                argmin_dual.append(M[-1, i])
                break
        else:
            argmin_dual.append(S.Zero)
    return M[-1, -1], argmax, argmin_dual
