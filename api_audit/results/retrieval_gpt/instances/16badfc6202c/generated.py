def nullspace_from_rref(A, pivots=None):
    """Returns the nullspace for a SDM matrix A in RREF.

    Parameters:
    A : :class:`~.SDM`
        The matrix in reduced row echelon form (RREF).
    pivots : list, optional
        Indices of pivot columns. If not provided, they are inferred from the matrix.

    Returns:
    tuple
        A tuple containing the nullspace matrix and a list of non-pivot column indices.
    """
    m, n = A.shape

    if pivots is None:
        pivots = []
        for i in range(m):
            row = A.get(i, {})
            if row:
                pivots.append(min(row))
    else:
        pivots = list(pivots)

    pivot_set = set(pivots)
    nonpivots = [j for j in range(n) if j not in pivot_set]

    if not nonpivots:
        return A.new({}, (n, 0), A.domain), nonpivots

    null_data = {}

    for k, j in enumerate(nonpivots):
        col = {j: A.domain.one}
        for i, p in enumerate(pivots):
            aij = A.get(i, {}).get(j, A.domain.zero)
            if aij != A.domain.zero:
                col[p] = -aij
        for r, v in col.items():
            if v != A.domain.zero:
                null_data.setdefault(r, {})[k] = v

    return A.new(null_data, (n, len(nonpivots)), A.domain), nonpivots
