def _eval_evalf(self, prec):
    """Evaluates the Dyadic object to a given precision."""
    return Dyadic([(coeff.evalf(n=prec_to_dps(prec)), left, right) for coeff, left, right in self.args])
