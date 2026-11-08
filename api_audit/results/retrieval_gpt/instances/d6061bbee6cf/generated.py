def _recursive_to_string(doprint, arg):
    """Functions in lambdify accept both sympy types and non-sympy types such as
    python lists and tuples. This method ensures that we only call the doprint
    method of the printer with SymPy types (so that the printer safely can use
    SymPy-methods).

    Parameters
    ----------
    doprint : callable
        The printer's 'doprint' method.
    arg : object
        The object to be converted to a string.

    Raises
    ------
    NotImplementedError
        If the type of 'arg' is not handled.

    Returns
    -------
    str
        The string representation of 'arg' suitable for printing.
    """
    from sympy.core.basic import Basic
    from sympy.core.containers import Tuple

    if isinstance(arg, Basic):
        return doprint(arg)

    if isinstance(arg, tuple):
        return "(" + ", ".join(_recursive_to_string(doprint, a) for a in arg) + ("," if len(arg) == 1 else "") + ")"

    if isinstance(arg, list):
        return "[" + ", ".join(_recursive_to_string(doprint, a) for a in arg) + "]"

    if isinstance(arg, dict):
        items = []
        for k, v in arg.items():
            ks = _recursive_to_string(doprint, k)
            vs = _recursive_to_string(doprint, v)
            items.append(f"{ks}: {vs}")
        return "{" + ", ".join(items) + "}"

    if isinstance(arg, set):
        if not arg:
            return "set()"
        return "{" + ", ".join(_recursive_to_string(doprint, a) for a in arg) + "}"

    if isinstance(arg, frozenset):
        if not arg:
            return "frozenset()"
        return "frozenset({" + ", ".join(_recursive_to_string(doprint, a) for a in arg) + "})"

    if isinstance(arg, Tuple):
        return doprint(arg)

    if isinstance(arg, (str, int, float, complex, bool)) or arg is None:
        return repr(arg)

    raise NotImplementedError("unhandled type: %s, %s" % (type(arg), arg))
