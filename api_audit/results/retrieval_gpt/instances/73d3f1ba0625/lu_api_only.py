def lu_solve(a, b):
    """Solve the equation ax = b using LU decomposition.

    Compute the solution to the linear equation system Ax = b using LU decomposition.

    Parameters:
    a : Matrix
        The coefficient matrix A.
    b : Matrix
        The right-hand side vector b.

    Raises:
    ValueError
        If the dimensions of the matrices a and b are incompatible for matrix multiplication.

    Returns:
    Matrix
        The solution vector x such that Ax = b.
    """
    if a.rows != b.rows:
        raise ValueError("The dimensions of a and b are incompatible for solving Ax = b.")
    L, U, swaps = a.lu()
    x = a.zeros((a.shape[1], b.shape[1]), a.domain)
    ddm_ilu_solve(x, L, U, swaps, b)
    return x
