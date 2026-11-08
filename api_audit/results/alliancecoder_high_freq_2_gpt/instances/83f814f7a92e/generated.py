def cse_release_variables(r, e):
    """
    Return tuples giving ``(a, b)`` where ``a`` is a symbol and ``b`` is
    either an expression or None. The value of None is used when a symbol is
    no longer needed for subsequent expressions.
    """
    if not r and not e:
        return []

    # Count how many future uses each replacement symbol has in replacements
    # and final expressions.
    use_count = {sym: 0 for sym, _ in r}

    for _, expr in r:
        free = getattr(expr, "free_symbols", set())
        for s in free:
            if s in use_count:
                use_count[s] += 1

    for expr in e:
        free = getattr(expr, "free_symbols", set())
        for s in free:
            if s in use_count:
                use_count[s] += 1

    out = []

    # Emit replacements in order, and release symbols as soon as their
    # remaining use count reaches zero.
    for sym, expr in r:
        out.append((sym, expr))
        free = getattr(expr, "free_symbols", set())
        for s in free:
            if s in use_count:
                use_count[s] -= 1
                if use_count[s] == 0:
                    out.append((s, None))

    # Process final expressions only to trigger any remaining releases.
    for expr in e:
        free = getattr(expr, "free_symbols", set())
        for s in free:
            if s in use_count:
                use_count[s] -= 1
                if use_count[s] == 0:
                    out.append((s, None))

    return out
