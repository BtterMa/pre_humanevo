def ddm_irref_den(a, K):
    """Compute the fraction-free reduced row echelon form (RREF) of a matrix in place and return the denominator of the RREF and a list of pivot columns."""
    m = len(a)
    n = len(a[0]) if m else 0
    pivots = []

    if m == 0 or n == 0:
        one = K.one if hasattr(K, "one") else 1
        return one, pivots

    def is_zero(x):
        try:
            return x == K.zero
        except Exception:
            return x == 0

    one = K.one if hasattr(K, "one") else 1
    den = one
    row = 0

    for col in range(n):
        if row >= m:
            break

        pivot_row = None
        for r in range(row, m):
            if not is_zero(a[r][col]):
                pivot_row = r
                break

        if pivot_row is None:
            continue

        if pivot_row != row:
            a[row], a[pivot_row] = a[pivot_row], a[row]

        p = a[row][col]

        # Eliminate pivot column in all other rows using fraction-free updates
        for r in range(m):
            if r == row:
                continue
            x = a[r][col]
            if is_zero(x):
                continue
            rr = a[r]
            pr = a[row]
            for c in range(n):
                rr[c] = p * rr[c] - x * pr[c]
                if den != one:
                    rr[c] = rr[c] / den
            rr[col] = K.zero if hasattr(K, "zero") else 0

        pivots.append(col)
        den = p
        row += 1

    return den, pivots
