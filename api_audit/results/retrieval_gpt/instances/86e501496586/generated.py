def get_refs(self):
    """
    Get all the references used in the expressions.

    Returns:
        set: A set containing references used in the expression.
    """
    refs = set()

    def _collect(value):
        if value is None:
            return
        if hasattr(value, "get_refs") and callable(value.get_refs):
            refs.update(value.get_refs())
        elif hasattr(value, "name"):
            refs.add(value.name)
        elif isinstance(value, (list, tuple, set)):
            for item in value:
                _collect(item)

    if hasattr(self, "expressions"):
        for expr in self.expressions:
            _collect(expr)
    elif hasattr(self, "source_expressions"):
        for expr in self.source_expressions:
            _collect(expr)

    return refs
