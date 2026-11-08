def matrix_derive(expr, x):
    """Derive a matrix expression with respect to a variable. """
    try:
        d = expr.diff(x)
    except ValueError:
        try:
            from sympy import Function
            d = Function('D')(expr, x)
        except Exception:
            d = None
    return str(d)
