def _hprint_Pow(self, expr, rational=False, sqrt='math.sqrt'):
    PREC = precedence(expr)
    if expr.exp is S.NegativeOne and not rational:
        return '1/%s' % self.parenthesize(expr.base, PREC)

    if expr.exp is S.Half and not rational:
        return '%s(%s)' % (self._module_format(sqrt), self._print(expr.base))

    if expr.is_commutative:
        if rational:
            p, q = expr.exp.as_numer_denom()
            if q is S.One:
                return '%s**%s' % (self.parenthesize(expr.base, PREC),
                                   self.parenthesize(p, PREC))
            return '%s**(%s/%s)' % (self.parenthesize(expr.base, PREC),
                                    self._print(p), self._print(q))
        return '%s**%s' % (self.parenthesize(expr.base, PREC),
                           self.parenthesize(expr.exp, PREC))

    return 'Pow(%s, %s)' % (self._print(expr.base), self._print(expr.exp))
