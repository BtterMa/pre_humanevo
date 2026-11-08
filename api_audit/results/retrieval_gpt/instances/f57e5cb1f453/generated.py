def ddm_idet(a, K):
    """Transforms a matrix into echelon form and returns its determinant."""
    n = len(a)
    if n == 0:
        return K.one if hasattr(K, "one") else 1

    m = len(a[0]) if n else 0
    if n != m:
        raise ValueError("determinant is defined for square matrices only")

    for row in a:
        if len(row) != m:
            raise ValueError("inconsistent row size in matrix")

    det_sign = K.one if hasattr(K, "one") else 1
    prev = K.one if hasattr(K, "one") else 1

    for k in range(n - 1):
        pivot_row = k
        while pivot_row < n and a[pivot_row][k] == 0:
            pivot_row += 1

        if pivot_row == n:
            return K.zero if hasattr(K, "zero") else 0

        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            det_sign = -det_sign

        pivot = a[k][k]

        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * pivot - a[i][k] * a[k][j]
                if k > 0:
                    num = K.exquo(num, prev) if hasattr(K, "exquo") else num // prev
                a[i][j] = num
            a[i][k] = K.zero if hasattr(K, "zero") else 0

        prev = pivot

    det = a[n - 1][n - 1]
    return det_sign * det
