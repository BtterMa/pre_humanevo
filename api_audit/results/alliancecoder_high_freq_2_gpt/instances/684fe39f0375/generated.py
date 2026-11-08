def _parse_Function(*args):
    if len(args) == 1:
        expr = args[0]
        free = tuple(sorted(expr.free_symbols, key=lambda s: s.sort_key()))
        return Lambda(free, expr)
    elif len(args) == 2:
        return Lambda(args[0], args[1])
    else:
        raise SyntaxError("Function expects 1 or 2 arguments")
