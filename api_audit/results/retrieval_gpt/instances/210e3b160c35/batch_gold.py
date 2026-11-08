def _get_matrix(self, expr, sparse=False):
    if expr.cols == 0 or expr.rows == 0:
        _strM = 'Matrix([], storage = {storage})'.format(
            storage='sparse' if sparse else 'rectangular')
    else:
        _strM = 'Matrix({list}, storage = {storage})'.format(
            list=self._print(expr.tolist()),
            storage='sparse' if sparse else 'rectangular')
    return _strM
