def _print_And(self, expr):
    """Logical And printer."""
    return r" \wedge ".join(self.parenthesize(arg, precedence(expr)) for arg in expr.args)
