def get_refs(self):
    refs = set()
    for expr in self.get_source_expressions():
        refs.update(expr.get_refs())
    return refs
