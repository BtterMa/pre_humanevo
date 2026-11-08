def doit(self, deep: bool = True, evaluate: bool = True, **hints: Any) -> Expr:
    """Evaluate the expression defining the function."""
    expr = self.expr
    if deep:
        expr = expr.doit(deep=deep, evaluate=evaluate, **hints)
    hints["evaluate"] = evaluate
    rv = self.func(expr, *self.variable_count, **hints)
    if rv != self and rv.has(Derivative):
        rv = rv.doit(deep=deep, evaluate=evaluate, **hints)
    return rv
