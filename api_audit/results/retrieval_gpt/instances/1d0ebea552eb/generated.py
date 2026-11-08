def _print_Pow(self, expr, **kwargs):
    """Prints a power expression in a formatted string."""
    base, exp = expr.as_base_exp()

    if exp == 1:
        return self._print(base)

    if exp == -1:
        return "1/%s" % self.parenthesize(base, PRECEDENCE["Pow"])

    if exp == 1/2:
        return "sqrt(%s)" % self._print(base)

    if exp.is_Rational and exp.q == 2 and exp.p == 1:
        return "sqrt(%s)" % self._print(base)

    if exp.is_Rational and exp.q == 2 and exp.p == -1:
        return "1/sqrt(%s)" % self._print(base)

    return "%s**%s" % (
        self.parenthesize(base, PRECEDENCE["Pow"]),
        self.parenthesize(exp, PRECEDENCE["Pow"]),
    )
