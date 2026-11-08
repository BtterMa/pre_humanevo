def _hprint_Pow(self, expr, rational=False, sqrt='math.sqrt'):
    """Printing helper function for ``Pow``

    Notes
    =====

    This only preprocesses the ``sqrt`` as math formatter

    Examples
    ========

    >>> from sympy.functions import sqrt
    >>> from sympy.printing.pycode import PythonCodePrinter
    >>> from sympy.abc import x

    Python code printer automatically looks up ``math.sqrt``.

    >>> printer = PythonCodePrinter({'standard':'python3'})
    >>> printer._hprint_Pow(sqrt(x), rational=True)
    'x**(1/2)'
    >>> printer._hprint_Pow(sqrt(x), rational=False)
    'math.sqrt(x)'
    >>> printer._hprint_Pow(1/sqrt(x), rational=True)
    'x**(-1/2)'
    >>> printer._hprint_Pow(1/sqrt(x), rational=False)
    '1/math.sqrt(x)'

    Using sqrt from numpy or mpmath

    >>> printer._hprint_Pow(sqrt(x), sqrt='numpy.sqrt')
    'numpy.sqrt(x)'
    >>> printer._hprint_Pow(sqrt(x), sqrt='mpmath.sqrt')
    'mpmath.sqrt(x)'

    See Also
    ========

    sympy.printing.str.StrPrinter._print_Pow
    """
    PREC = precedence(expr)

    if expr.exp == S.Half and not rational:
        func = self._module_format(sqrt)
        arg = self._print(expr.base)
        return '{func}({arg})'.format(func=func, arg=arg)

    if expr.is_commutative:
        if -expr.exp is S.Half and not rational:
            func = self._module_format(sqrt)
            num = self._print(S.One)
            arg = self._print(expr.base)
            return "{num}/{func}({arg})".format(
                num=num, func=func, arg=arg)

    base_str = self.parenthesize(expr.base, PREC, strict=False)
    exp_str = self.parenthesize(expr.exp, PREC, strict=False)
    return "{}**{}".format(base_str, exp_str)
