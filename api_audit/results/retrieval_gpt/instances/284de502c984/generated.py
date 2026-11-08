def _second_enlargement(H, p, q):
    """Perform the second enlargement in the Round Two algorithm.

    Parameters
    ----------
    H : module
        The module.
    p : int
        The first prime number.
    q : int
        The second prime number.

    Returns
    -------
    tuple
        A tuple containing the result of the second enlargement and the nilradical modulo p.
    """
    try:
        from sympy.polys.domains import ZZ
        from sympy.polys.matrices import DomainMatrix
        from sympy.matrices.normalforms import smith_normal_form
    except Exception:
        raise ImportError("Required SymPy components are not available.")

    M = H
    if hasattr(H, "rep"):
        M = H.rep
    if hasattr(M, "to_Matrix"):
        M = M.to_Matrix()
    elif isinstance(M, DomainMatrix):
        M = M.to_Matrix()

    S = smith_normal_form(M, domain=ZZ)
    diag = []
    rows = min(S.rows, S.cols)
    for i in range(rows):
        d = int(S[i, i])
        if d != 0:
            diag.append(abs(d))

    nilradical_mod_p = [d % p for d in diag if d % p == 0]
    enlargement = [(d // p) if d % p == 0 else d for d in diag]

    return enlargement, nilradical_mod_p
