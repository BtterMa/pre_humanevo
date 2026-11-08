def ddm_irref_den(a, K):
    """Compute the fraction-free reduced row echelon form (RREF) of a matrix in place and return the denominator of the RREF and a list of pivot columns."""
    m = len(a)
    n = len(a[0]) if m else 0
    zero = K.zero
    one = K.one

    d = one
    pivots = []
    i = 0

    for j in range(n):
        if i >= m:
            break

        ip = None
        for k in range(i, m):
            if a[k][j] != zero:
                ip = k
                break
        if ip is None:
            continue

        if ip != i:
            a[i], a[ip] = a[ip], a[i]

        aij = a[i][j]

        # Eliminate all other rows in column j using fraction-free updates.
        for k in range(m):
            if k == i:
                continue
            akj = a[k][j]
            if akj == zero:
                continue
            rowk = a[k]
            rowi = a[i]
            for l in range(n):
                rowk[l] = (aij * rowk[l] - akj * rowi[l]) / d

        d = aij
        pivots.append(j)
        i += 1

    # Scale to make pivots equal to common denominator d and clear non-pivots in pivot rows.
    if pivots:
        for r, c in enumerate(pivots):
            piv = a[r][c]
            if piv != d:
                row = a[r]
                for l in range(n):
                    row[l] = (d * row[l]) / piv
            row = a[r]
            for l in range(n):
                if l == c:
                    row[l] = d
                elif l in pivots:
                    row[l] = zero

        for r in range(len(pivots), m):
            for l in range(n):
                a[r][l] = zero
    else:
        d = one

    return d, pivots
