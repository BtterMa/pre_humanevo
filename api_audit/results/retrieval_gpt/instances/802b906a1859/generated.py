def _apply_func(self, func, *args, **kwargs):
    """Apply a given function to the left-hand side and/or right-hand side of a relation, returning the updated relation."""
    lhs = self.lhs()
    rhs = self.rhs()
    return func(lhs, rhs, *args, **kwargs)
