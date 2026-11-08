def _print_Derivative(self, expr):
    _f, (_var, _order) = expr.args

    if _order != 1:
        _second_arg = '{var}${order}'.format(var=self._print(_var),
                                             order=self._print(_order))
    else:
        _second_arg = '{var}'.format(var=self._print(_var))
    return 'diff({func_expr}, {sec_arg})'.format(func_expr=self._print(_f), sec_arg=_second_arg)
