def resolve_expression(self, *args, **kwargs):
    """
    Resolve the expression by recursively resolving each expression in the ordering
    and then calling the superclass's resolve_expression method.
    """
    if hasattr(self, "ordering") and self.ordering is not None:
        self.ordering = [
            expr.resolve_expression(*args, **kwargs)
            if hasattr(expr, "resolve_expression")
            else expr
            for expr in self.ordering
        ]
    return super().resolve_expression(*args, **kwargs)
