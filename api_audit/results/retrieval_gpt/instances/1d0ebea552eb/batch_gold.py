def _print_Pow(self, expr, **kwargs):
    PREC = precedence(expr)
    if expr.exp == -1:
        return '1/%s' % (self.parenthesize(expr.base, PREC))
    elif expr.exp == 0.5 or expr.exp == S(1) / 2:
        return 'sqrt(%s)' % self._print(expr.base)
    elif expr.exp == -0.5 or expr.exp == -S(1) / 2:
        return '1/sqrt(%s)' % self._print(expr.base)
    else:
        return '{base}^{exp}'.format(
            base=self.parenthesize(expr.base, PREC),
            exp=self.parenthesize(expr.exp, PREC))
