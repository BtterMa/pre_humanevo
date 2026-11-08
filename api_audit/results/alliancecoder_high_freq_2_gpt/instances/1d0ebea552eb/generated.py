def _print_Pow(self, expr, **kwargs):
    from sympy import Rational, S

    PREC = precedence(expr)
    if expr.exp is S.Half and not rational:
        return "sqrt(%s)" % self._print(expr.base, **kwargs)
    if expr.exp is S.NegativeOne:
        return '%s/%s' % ('1', self.parenthesize(expr.base, PREC, strict=False))
    if expr.exp is Rational(1, 3) and not rational:
        return "cbrt(%s)" % self._print(expr.base, **kwargs)
    if expr.exp.is_Rational and expr.exp.p == 1 and expr.exp.q != 1 and not rational:
        return "%s**(%s)" % (
            self.parenthesize(expr.base, PREC, strict=False),
            self._print(expr.exp, **kwargs)
        )
    return '%s**%s' % (
        self.parenthesize(expr.base, PREC, strict=False),
        self.parenthesize(expr.exp, PREC, strict=False)
    )
