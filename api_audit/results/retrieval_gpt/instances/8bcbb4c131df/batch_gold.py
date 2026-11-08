def _print_FunctionMatrix(self, expr):
    from sympy.core.function import Lambda
    from sympy.abc import i, j
    lamda = expr.lamda
    if not isinstance(lamda, Lambda):
        lamda = Lambda((i, j), lamda(i, j))
    return '{}(lambda {}: {}, {})'.format(self._module_format('numpy.fromfunction'),
        ', '.join(self._print(arg) for arg in lamda.args[0]),
        self._print(lamda.args[1]), self._print(expr.shape))
