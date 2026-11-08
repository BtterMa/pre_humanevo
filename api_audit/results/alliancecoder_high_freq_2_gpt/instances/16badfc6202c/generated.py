def nullspace_from_rref(A, pivots=None):
    """
    Returns nullspace for a :py:class:`~.SDM` matrix ``A`` in RREF.

    The domain of the matrix can be any domain.

    The matrix must already be in reduced row echelon form (RREF).
    """
    m, n = A.shape
    K = A.domain

    if pivots is None:
        pivots = []
        for i in range(m):
            row = A.get(i, None)
            if row:
                pivots.append(min(row))

    pivot_set = set(pivots)
    nonpivots = [j for j in range(n) if j not in pivot_set]

    if not nonpivots:
        return A.new({}, (0, n), K), nonpivots

    pivots_to_rows = {p: i for i, p in enumerate(pivots)}
    basis = {}

    one = K.one
    minus_one = -one

    for k, j in enumerate(nonpivots):
        vec = {j: one}
        for p in pivots:
            i = pivots_to_rows[p]
            aij = A.get(i, {}).get(j, None)
            if aij:
                vec[p] = minus_one * aij
        basis[k] = vec

    return A.new(basis, (len(nonpivots), n), K), nonpivots
