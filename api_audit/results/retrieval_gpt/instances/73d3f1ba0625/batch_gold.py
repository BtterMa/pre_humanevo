def lu_solve(a, b):
    """x where a*x = b"""
    m, n = a.shape
    m2, o = b.shape
    a._check(a, 'lu_solve', b, m, m2)

    L, U, swaps = a.lu()
    x = a.zeros((n, o), a.domain)
    ddm_ilu_solve(x, L, U, swaps, b)
    return x
