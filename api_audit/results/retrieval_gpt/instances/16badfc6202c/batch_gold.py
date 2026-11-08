def nullspace_from_rref(A, pivots=None):
    """
    Returns nullspace for a :py:class:`~.SDM` matrix ``A`` in RREF.

    The domain of the matrix can be any domain.

    The matrix must already be in reduced row echelon form (RREF).

    Examples
    ========

    >>> from sympy import QQ
    >>> from sympy.polys.matrices.sdm import SDM
    >>> A = SDM({0:{0:QQ(1), 1:QQ(2)}, 1:{0: QQ(2), 1: QQ(4)}}, (2, 2), QQ)
    >>> A_rref, pivots = A.rref()
    >>> A_null, nonpivots = A_rref.nullspace_from_rref(pivots)
    >>> A_null
    {0: {0: -2, 1: 1}}
    >>> pivots
    [0]
    >>> nonpivots
    [1]

    See Also
    ========

    sympy.polys.matrices.domainmatrix.DomainMatrix.nullspace
        The higher-level function that would usually be called instead of
        calling this one directly.

    sympy.polys.matrices.domainmatrix.DomainMatrix.nullspace_from_rref
        The higher-level direct equivalent of this function.

    sympy.polys.matrices.ddm.DDM.nullspace_from_rref
        The equivalent function for dense :py:class:`~.DDM` matrices.

    """
    m, n = A.shape
    K = A.domain

    if pivots is None:
        pivots = sorted(map(min, A.values()))

    if not pivots:
        return A.eye((n, n), K), list(range(n))
    elif len(pivots) == n:
        return A.zeros((0, n), K), []

    # In fraction-free RREF the nonzero entry inserted for the pivots is
    # not necessarily 1.
    pivot_val = A[0][pivots[0]]
    assert not K.is_zero(pivot_val)

    pivots_set = set(pivots)

    # Loop once over all nonzero entries making a map from column indices
    # to the nonzero entries in that column along with the row index of the
    # nonzero entry. This is basically the transpose of the matrix.
    nonzero_cols = defaultdict(list)
    for i, Ai in A.items():
        for j, Aij in Ai.items():
            nonzero_cols[j].append((i, Aij))

    # Usually in SDM we want to avoid looping over the dimensions of the
    # matrix because it is optimised to support extremely sparse matrices.
    # Here in nullspace though every zero column becomes a nonzero column
    # so we need to loop once over the columns at least (range(n)) rather
    # than just the nonzero entries of the matrix. We can still avoid
    # an inner loop over the rows though by using the nonzero_cols map.
    basis = []
    nonpivots = []
    for j in range(n):
        if j in pivots_set:
            continue
        nonpivots.append(j)

        vec = {j: pivot_val}
        for ip, Aij in nonzero_cols[j]:
            vec[pivots[ip]] = -Aij

        basis.append(vec)

    sdm = dict(enumerate(basis))
    A_null = A.new(sdm, (len(basis), n), K)

    return (A_null, nonpivots)
