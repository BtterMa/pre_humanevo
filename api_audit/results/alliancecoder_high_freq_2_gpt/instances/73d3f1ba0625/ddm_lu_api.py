def lu_solve(a, b):
    """Solve the equation ax = b using LU decomposition."""

    """Compute the solution to the linear equation system Ax = b using LU decomposition.


    Parameters:
    a : Matrix
        The coefficient matrix A.
    b : Matrix
        The right-hand side vector b.


     Raises:
    ValueError
        If the dimensions of the matrices a and b are incompatible for matrix multiplication.


    :   Returns:
    Matrix
        The solution vector x such that Ax = b.
    """
    if a.cols != b.rows:
        raise ValueError("The dimensions of a and b are incompatible for matrix multiplication.")
    m,n = a.shape
    _,o = b.shape
    L,U,swaps = a.lu()
    x = a.zeros((n,o),a.domain)
    ddm_ilu_solve(x,L,U,swaps,b)
    return x
