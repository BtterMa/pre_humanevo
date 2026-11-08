def ddm_idet(a, K):
    """Transforms a matrix into echelon form and returns its determinant."""

    m = len(a)
    if not m:
        return K.one
    n = len(a[0])
    if m != n:
        raise ValueError("Determinant of non-square matrix")

    d = K.one
    uf = K.one
    sign = K.one
    k = 0

    for i in range(m):
        ip = None
        for r in range(i, m):
            if a[r][i] != K.zero:
                ip = r
                break

        if ip is None:
            return K.zero

        if ip != i:
            a[i], a[ip] = a[ip], a[i]
            sign = -sign

        pivot = a[i][i]

        for r in range(i + 1, m):
            ar_i = a[r][i]
            if ar_i == K.zero:
                continue
            row_r = a[r]
            row_i = a[i]
            for c in range(i + 1, n):
                row_r[c] = K.exquo(pivot * row_r[c] - ar_i * row_i[c], d)
            row_r[i] = K.zero

        d = pivot
        uf = pivot
        k += 1

    return sign * uf
