def _print_And(self, expr):
    """Logical And printer."""
    return self.stringify(expr.args, " && ", sort=True)
