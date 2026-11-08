def linear_programming(A, B, C, D=ImmutableMatrix([0])):
    from sympy import Matrix, ImmutableMatrix, Rational, oo

    A = Matrix(A)
    B = Matrix(B)
    C = Matrix(C)
    D = Matrix(D)

    m, n = A.shape

    if B.cols != 1 or B.rows != m:
        raise ValueError("B must be a column matrix with as many rows as A.")
    if C.rows != 1 or C.cols != n:
        raise ValueError("C must be a row matrix with as many columns as A.")

    if D.rows == 1 and D.cols == 1:
        d0 = D[0, 0]
    elif D.rows * D.cols == 1:
        d0 = D[0]
    else:
        raise ValueError("D must be a scalar (1x1 matrix).")

    for i in range(m):
        if B[i, 0].is_number and B[i, 0] < 0:
            A.row_op(i, lambda _, j: -A[i, j])
            B[i, 0] = -B[i, 0]

    tab = Matrix.zeros(m + 1, n + m + 1)
    for i in range(m):
        for j in range(n):
            tab[i, j] = A[i, j]
        tab[i, n + i] = 1
        tab[i, -1] = B[i, 0]

    for j in range(n):
        tab[m, j] = -C[0, j]
    tab[m, -1] = d0

    basis = [n + i for i in range(m)]

    def pivot(tableau, r, c):
        pv = tableau[r, c]
        tableau.row_op(r, lambda v, _: v / pv)
        for rr in range(tableau.rows):
            if rr == r:
                continue
            factor = tableau[rr, c]
            if factor != 0:
                tableau.row_op(rr, lambda v, j: v - factor * tableau[r, j])

    while True:
        entering = None
        best = Rational(0)
        for j in range(n + m):
            val = tab[m, j]
            if val.is_number:
                if val < best:
                    best = val
                    entering = j
            else:
                if val.is_negative:
                    entering = j
                    break

        if entering is None:
            break

        leaving = None
        min_ratio = None
        for i in range(m):
            aij = tab[i, entering]
            if aij.is_number and aij > 0:
                ratio = tab[i, -1] / aij
                if leaving is None or ratio < min_ratio:
                    min_ratio = ratio
                    leaving = i
            elif (not aij.is_number) and aij.is_positive:
                ratio = tab[i, -1] / aij
                if leaving is None or ratio < min_ratio:
                    min_ratio = ratio
                    leaving = i

        if leaving is None:
            raise ValueError("Linear program is unbounded.")

        pivot(tab, leaving, entering)
        basis[leaving] = entering

    x = Matrix.zeros(n, 1)
    for i in range(m):
        if basis[i] < n:
            x[basis[i], 0] = tab[i, -1]

    y = Matrix.zeros(m, 1)
    for i in range(m):
        y[i, 0] = tab[m, n + i]

    optimum = tab[m, -1]
    if optimum is oo or optimum == -oo:
        raise ValueError("Linear program is unbounded.")

    return optimum, list(x), list(y)
