def is_sq_maxrank_HNF(dm):
    """
    Say whether a :py:class:`~.DomainMatrix` is in that special case of Hermite
    Normal Form, in which the matrix is also square and of maximal rank.
    """
    if not dm.domain.is_ZZ:
        return False
    m, n = dm.shape
    if m != n:
        return False

    K = dm.domain
    zero = K.zero

    # In square maximal-rank HNF the matrix is upper triangular with
    # strictly positive diagonal entries and reduced entries above pivots:
    # 0 <= a[i, j] < a[j, j] for i < j.
    for i in range(n):
        d = dm[i, i].element

        # Maximal rank requires all pivots nonzero; HNF requires positivity.
        if d == zero or K.is_negative(d):
            return False

        # Entries below diagonal must be zero.
        for j in range(i):
            if dm[i, j].element != zero:
                return False

        # Entries above diagonal must be reduced modulo the pivot.
        for j in range(i + 1, n):
            a = dm[i, j].element
            if not 0 <= a < d:
                return False

    return True
