def eqsimp(eq, **kwargs):
    from sympy.core.relational import Relational

    if not isinstance(eq, Relational):
        return eq

    # Use the native relational simplifier (supports measure/ratio kwargs)
    r = eq._eval_simplify(**kwargs)

    # Ensure canonical ordering/sign normalization
    if getattr(r, "is_Relational", False):
        return r.canonical
    return r
