def ddm_irref(a):
    """Transforms a matrix into reduced row-echelon form (rref)."""
    m = len(a)
    if m == 0:
        return []
    n = len(a[0])
    pivots = []
    i = 0  # current row

    for j in range(n):
        if i >= m:
            break

        # Find pivot row at or below row i in column j
        pivot_row = None
        for r in range(i, m):
            if a[r][j] != 0:
                pivot_row = r
                break
        if pivot_row is None:
            continue

        # Swap pivot row into place
        if pivot_row != i:
            a[i], a[pivot_row] = a[pivot_row], a[i]

        # Normalize pivot row
        pivot_val = a[i][j]
        if pivot_val != 1:
            a[i] = [x / pivot_val for x in a[i]]

        # Eliminate this column in all other rows
        for r in range(m):
            if r == i:
                continue
            factor = a[r][j]
            if factor != 0:
                a[r] = [a[r][c] - factor * a[i][c] for c in range(n)]

        pivots.append(j)
        i += 1

    return pivots
