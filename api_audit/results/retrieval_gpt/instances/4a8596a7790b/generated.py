def is_sq_maxrank_HNF(dm):
    """Say whether a DomainMatrix is in that special case of Hermite Normal Form, in which the matrix is also square and of maximal rank."""
    if dm is None:
        return False
    if not hasattr(dm, "shape") or not hasattr(dm, "rep") or not hasattr(dm, "domain"):
        return False

    m, n = dm.shape
    if m != n:
        return False

    rep = dm.rep

    if hasattr(rep, "is_zero") and rep.is_zero:
        return True

    rows = None
    if hasattr(rep, "to_list"):
        rows = rep.to_list()
    elif hasattr(rep, "rep"):
        rows = rep.rep
    else:
        try:
            rows = list(rep)
        except TypeError:
            return False

    if len(rows) != m:
        return False

    for i in range(m):
        row = rows[i]
        if len(row) != n:
            return False
        for j in range(i):
            if row[j] != 0:
                return False
        if row[i] == 0:
            return False
        for j in range(i + 1, n):
            if row[j] != 0:
                return False
    return True
