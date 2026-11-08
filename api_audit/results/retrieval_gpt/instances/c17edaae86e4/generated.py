def _hprint_Pow(self, expr, rational=False, sqrt='math.sqrt'):
    """Printing helper function for `Pow`.

    Parameters:
        expr : sympy.Pow
            The `Pow` expression to be printed.
        rational : bool, optional
            If True, prints the expression in a rational form, default is False.
        sqrt : str, optional
            The string representation of the square root function, default is 'math.sqrt'.

    Returns:
        str
            The string representation of the `Pow` expression.
    """
    from sympy import S, Rational, Pow

    base, exp = expr.as_base_exp()

    if exp == S.Half:
        return f"{sqrt}({self._print(base)})"

    if rational and isinstance(exp, Rational):
        if exp.q == 1:
            return f"({self._print(base)})**{exp.p}"
        return f"({self._print(base)})**({exp.p}/{exp.q})"

    if exp.is_Rational and exp.q != 1:
        return f"({self._print(base)})**({self._print(exp)})"

    return f"({self._print(base)})**({self._print(exp)})"
