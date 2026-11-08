def _get_matrix(self, expr, sparse=False):
    """Return a string representation of the given matrix.

    Parameters:
        expr : Matrix
            The matrix to be converted to a string.
        sparse : bool, optional
            If True, the matrix is treated as sparse. Default is False.

    Returns:
        str
            A string representation of the matrix, including its storage type.
    """
    if sparse:
        kind = "sparse"
    else:
        kind = "rectangular"

    try:
        rows = expr.rows
        cols = expr.cols
    except AttributeError:
        return f"{kind} matrix: {expr}"

    return f"{kind} matrix ({rows}x{cols}): {expr}"
