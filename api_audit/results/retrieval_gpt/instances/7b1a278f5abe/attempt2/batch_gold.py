def resolve_expression(self, *args, **kwargs):
    self.ordering = [expr.resolve_expression(*args, **kwargs) for expr in self.ordering]
    return super().resolve_expression(*args, **kwargs)
