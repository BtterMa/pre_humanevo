def linear_programming(A, B, C, D=ImmutableMatrix([0])):
    """Perform linear programming to optimize a given objective function subject to inequality constraints.
    """
    from sympy import Matrix, S
    from sympy.matrices import ImmutableMatrix

    A = Matrix(A)
    B = Matrix(B)
    C = Matrix(C)
    D = Matrix(D)

    if A.rows != B.rows:
        raise ValueError("Incompatible dimensions for A and B.")
    if A.cols != C.cols:
        raise ValueError("Incompatible dimensions for A and C.")
    if D.shape not in [(1, 1), (A.rows, 1)]:
        raise ValueError("Incompatible dimensions for D.")

    if D.shape == (1, 1):
        D = Matrix([D[0]] * A.rows)

    m, n = A.rows, A.cols

    # Simplex tableau for max Cx + D subject to Ax <= B, x >= 0
    # Convert to standard form with slack variables.
    if any(b < 0 for b in list(B)):
        raise ValueError("This implementation requires B >= 0.")

    tableau = Matrix.zeros(m + 1, n + m + 1)

    for i in range(m):
        for j in range(n):
            tableau[i, j] = A[i, j]
        tableau[i, n + i] = 1
        tableau[i, -1] = B[i]

    for j in range(n):
        tableau[-1, j] = -C[j]
    tableau[-1, -1] = -sum(D)

    basis = list(range(n, n + m))

    def pivot(tab, r, c):
        p = tab[r, c]
        tab[r, :] = tab[r, :] / p
        for i in range(tab.rows):
            if i != r and tab[i, c] != 0:
                tab[i, :] = tab[i, :] - tab[i, c] * tab[r, :]
        return tab

    while True:
        entering = None
        for j in range(n + m):
            if tableau[-1, j] < 0:
                entering = j
                break
        if entering is None:
            break

        row = None
        min_ratio = None
        for i in range(m):
            if tableau[i, entering] > 0:
                ratio = tableau[i, -1] / tableau[i, entering]
                if min_ratio is None or ratio < min_ratio:
                    min_ratio = ratio
                    row = i

        if row is None:
            raise ValueError("Linear program is unbounded.")

        tableau = pivot(tableau, row, entering)
        basis[row] = entering

    x = Matrix.zeros(n, 1)
    for i, b in enumerate(basis):
        if b < n:
            x[b] = tableau[i, -1]

    y = Matrix.zeros(m, 1)
    for i in range(m):
        y[i] = -tableau[-1, n + i]

    optimum = tableau[-1, -1] + sum(D)
    return optimum, x, y
