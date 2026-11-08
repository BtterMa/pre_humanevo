def get_refs(self):
    refs = set()
    for expr in self.expressions:
        refs.update(expr.get_refs())
    return refs
