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

    tableau = Matrix.vstack(Matrix.hstack(A, B), Matrix.hstack(-C, Matrix([[D[0]]])))
    columns = ["x_%s" % j for j in range(A.cols)]
    rows = ["y_%s" % i for i in range(A.rows)]
    reduced, result_columns, result_rows = _simplex(tableau, columns.copy(), rows.copy())
    primal = [reduced[result_rows.index(label), -1] if label in result_rows else S.Zero for label in columns]
    dual = [reduced[-1, result_columns.index(label)] if label in result_columns else S.Zero for label in rows]
    return reduced[-1, -1], primal, dual
