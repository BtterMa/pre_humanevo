def resolve_expression(self, *args, **kwargs):
    self.expression = self.expression.resolve_expression(*args, **kwargs)
    return super().resolve_expression(*args, **kwargs)
