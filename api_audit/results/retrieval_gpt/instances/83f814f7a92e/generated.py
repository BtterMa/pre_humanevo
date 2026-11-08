def cse_release_variables(r, e):
    """Return tuples giving ``(a, b)`` where ``a`` is a symbol and ``b`` is either an expression or None.
    The value of None is used when a symbol is no longer needed for subsequent expressions.

    Parameters
    ----------
    r : list
        The list of symbols.
    e : list
        The list of expressions.

    Returns
    -------
    list
        List of tuples ``(a, b)`` where ``a`` is a symbol and ``b`` is either an expression or None.
    """
    if r is None:
        r = []
    if e is None:
        e = []

    syms = list(r)
    exprs = list(e)

    # Count usages of each temporary symbol in all expressions
    use_count = {s: 0 for s in syms}
    for ex in exprs:
        fs = getattr(ex, "free_symbols", set())
        for s in syms:
            if s in fs:
                use_count[s] += 1

    out = []
    active = []

    for s, ex in zip(syms, exprs):
        # Define current temporary
        out.append((s, ex))
        active.append(s)

        # Decrement use counts based on current expression references
        fs = getattr(ex, "free_symbols", set())
        for t in syms:
            if t in fs:
                use_count[t] -= 1

        # Release variables no longer needed
        for t in list(active):
            if use_count.get(t, 0) <= 0:
                out.append((t, None))
                active.remove(t)

    # If there are more expressions than symbols, consume remaining expressions
    # for dependency tracking and possible releases.
    if len(exprs) > len(syms):
        for ex in exprs[len(syms):]:
            fs = getattr(ex, "free_symbols", set())
            for t in syms:
                if t in fs:
                    use_count[t] -= 1
            for t in list(active):
                if use_count.get(t, 0) <= 0:
                    out.append((t, None))
                    active.remove(t)

    # Ensure all remaining active symbols are released
    for t in list(active):
        out.append((t, None))
        active.remove(t)

    return out
