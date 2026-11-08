def _full_implications_lines(self):
    """Yield lines to construct a dictionary of full implications based on defined facts."""
    yield "full_implications = {"
    for fact in sorted(self.defined_facts):
        implications = self.full_implications.get(fact, set())
        impls = ", ".join(repr(i) for i in sorted(implications))
        yield "    %r: {%s}," % (fact, impls)
    yield "}"
