def _print_FunctionMatrix(self, expr):
    lam = self._print(expr.lamda) if hasattr(expr, "lamda") else self._print(expr.lambda_)
    rows, cols = expr.shape
    return "%s(%s, %s, %s)" % (self._print(expr.__class__), lam, self._print(expr.rows if hasattr(expr, "rows") else rows), self._print(expr.cols if hasattr(expr, "cols") else cols))
