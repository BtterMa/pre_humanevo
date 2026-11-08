def _print_FunctionMatrix(self, expr):
    """Prints a FunctionMatrix."""
    lam = self._print(expr.lamda)
    rows = self._print(expr.rows)
    cols = self._print(expr.cols)
    return "FunctionMatrix(%s, %s, %s)" % (lam, rows, cols)
