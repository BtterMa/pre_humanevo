def eqsimp(eq, **kwargs):
    # standard simplify
    eq = relsimp(eq.function, eq.arguments, **kwargs)

    if not isinstance(eq.lhs, Expr) or not isinstance(eq.rhs, Expr):
        return eq
    free = eq.free_symbols
    if len(free) == 1:
        try:
            x = free.pop()
            m, b = linear_coeffs(
                _convert_to_Add(eq, evaluate=False), x)
            if m.is_zero is False:
                eqnew = eq.function(x, -b / m)
            else:
                eqnew = eq.function(m * x, -b)
            measure = kwargs['measure']
            if measure(eqnew) <= kwargs['ratio'] * measure(eq):
                eq = eqnew
        except ValueError:
            pass
    return eq.canonical
