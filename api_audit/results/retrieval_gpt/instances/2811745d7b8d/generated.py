def regular_point(self):
    """Returns a point on the implicit region.

    TODO: implement the algorithm to find regular point on a Conic.
    Now it iterates over a range and tries to find a point on the region.

    Parameters
    ==========

    None

    Raises
    ======

    NotImplementedError
        If no regular point can be found with the current heuristic.

    Returns
    =======

    tuple
        A tuple containing the coordinates of a point on the implicit region.
    """
    from sympy import Integer, Rational

    expr = getattr(self, "equation", None)
    if expr is None:
        expr = getattr(self, "expr", None)
    if expr is None:
        raise NotImplementedError("Conic equation is not available.")

    vars_candidates = []
    for attr in ("variables", "free_symbols"):
        v = getattr(self, attr, None)
        if v is not None:
            vars_candidates = list(v) if attr == "free_symbols" else list(v)
            break

    if not vars_candidates and hasattr(expr, "free_symbols"):
        vars_candidates = list(expr.free_symbols)

    if len(vars_candidates) < 2:
        raise NotImplementedError("Unable to determine conic variables.")

    x, y = sorted(vars_candidates[:2], key=lambda s: s.sort_key())

    # Search for an exact point first.
    search_values = [Integer(0), Integer(1), Integer(-1), Integer(2), Integer(-2)]
    search_values += [Rational(1, 2), Rational(-1, 2), Rational(3, 2), Rational(-3, 2)]

    for xv in search_values:
        for yv in search_values:
            try:
                if expr.subs({x: xv, y: yv}).equals(0):
                    return (xv, yv)
                if expr.subs({x: xv, y: yv}) == 0:
                    return (xv, yv)
            except Exception:
                continue

    # Broader integer sweep.
    for n in range(-10, 11):
        for m in range(-10, 11):
            xv = Integer(n)
            yv = Integer(m)
            try:
                val = expr.subs({x: xv, y: yv})
                if val.equals(0) or val == 0:
                    return (xv, yv)
            except Exception:
                continue

    raise NotImplementedError(
        "Could not find a regular point on the conic with current heuristic search."
    )
