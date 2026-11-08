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

    tab = Matrix([[A,B],[-C,D]])
    r_original = ['x_%s'%j for j in range(n)]
    s_original = ['y_%s'%j for j in range(m)]
    tab,r,s = _simplex(tab,r_original.copy(),s_original.copy())
    x = [tab[s.index(v),-1] if v in s else S.Zero for v in r_original]
    y = [tab[-1,r.index(v)] if v in r else S.Zero for v in s_original]
    return tab[-1,-1],x,y
