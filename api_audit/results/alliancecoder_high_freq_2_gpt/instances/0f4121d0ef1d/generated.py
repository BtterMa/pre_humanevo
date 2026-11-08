def _process_summations(sum_bound, *args):
    from sympy import S, oo

    if sum_bound == oo:
        sum_bound = S(sum_bound)
    res = []
    for arg in args:
        if hasattr(arg, "__iter__") and not isinstance(arg, (str, bytes)):
            try:
                if len(arg) == 3:
                    i, a, b = arg
                    if a is S.NegativeInfinity:
                        a = -sum_bound
                    elif a is S.Infinity:
                        a = sum_bound
                    if b is S.Infinity:
                        b = sum_bound
                    elif b is S.NegativeInfinity:
                        b = -sum_bound
                    res.append((i, a, b))
                    continue
            except Exception:
                pass
        res.append(arg)
    return res
