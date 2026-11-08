def _print_Derivative(self, expr):
    """Return a string representation of a derivative expression.

    Parameters:
        expr : Derivative
            The derivative expression to be converted to a string.

    Raises:
        None

    Returns:
        str
            A string representation of the derivative expression in the form of a 'diff' function call.
    """
    if not getattr(expr, "variable_count", None):
        return "diff(%s)" % self._print(expr.expr)

    args = [self._print(expr.expr)]
    for var, count in expr.variable_count:
        v = self._print(var)
        if count == 1:
            args.append(v)
        else:
            args.append("(%s, %s)" % (v, self._print(count)))
    return "diff(%s)" % ", ".join(args)
