def _print_Derivative(self, expr):
    dexpr = self._print(expr.expr)
    dvars = [self._print(v) for v in expr.variables]
    return 'diff(%s, %s)' % (dexpr, ', '.join(dvars))
