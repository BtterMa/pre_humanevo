def relsimp(func, args, **kwargs):
    from sympy.simplify.simplify import simplify

    measure = kwargs.get('measure', lambda x: x.count_ops())
    ratio = kwargs.get('ratio', 1.7)

    lhs = simplify(args[0], **kwargs)
    rhs = simplify(args[1], **kwargs)

    r = func(lhs, rhs)
    if getattr(r, 'is_Relational', False):
        r = r.canonical

    orig = func(*args)
    if getattr(orig, 'is_Relational', False):
        orig = orig.canonical

    try:
        if measure(r) <= ratio * measure(orig):
            return r
    except Exception:
        pass

    return orig
