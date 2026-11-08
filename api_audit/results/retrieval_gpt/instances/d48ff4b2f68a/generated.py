def _full_implications_lines(self):
    """Yield lines to construct a dictionary of full implications based on defined facts."""
    for fact in getattr(self, "facts", []):
        if hasattr(self, "_fact_to_full_implications_line"):
            yield self._fact_to_full_implications_line(fact)
        else:
            yield fact
