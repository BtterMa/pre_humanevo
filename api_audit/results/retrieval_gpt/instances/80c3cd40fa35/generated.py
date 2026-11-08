def ddm_irref(a):
    """Transforms a matrix into reduced row-echelon form (rref).

    Perform row reduction to echelon form (rref) on a given matrix.

    Parameters:
    a : list
        The matrix to be row-reduced to echelon form.

    Returns:
    list
        A list of pivot columns after row reduction.
    """
    m = len(a)
    n = len(a[0]) if m else 0
    pivots = []
    r = 0

    for c in range(n):
        pivot = None
        for i in range(r, m):
            if a[i][c] != 0:
                pivot = i
                break
        if pivot is None:
            continue

        if pivot != r:
            a[r], a[pivot] = a[pivot], a[r]

        pv = a[r][c]
        if pv != 1:
            inv = 1 / pv
            for j in range(c, n):
                a[r][j] *= inv

        for i in range(m):
            if i != r and a[i][c] != 0:
                factor = a[i][c]
                for j in range(c, n):
                    a[i][j] -= factor * a[r][j]

        pivots.append(c)
        r += 1
        if r == m:
            break

    return pivots
