def _eval_evalf(self, prec):
    """
    Evaluates the Dyadic object to a given precision.
    """
    d = type(self)(0)
    for coeff, first, second in self.args:
        d += coeff.evalf(prec_to_dps(prec)) * (first | second)
    return d
