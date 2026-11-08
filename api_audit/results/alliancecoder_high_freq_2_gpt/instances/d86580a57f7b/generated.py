def _apply_attr(self, attrname):
    """Apply a given attribute to the left-hand side and/or right-hand side of a relation, returning the updated relation."""
    if self.side == "lhs":
        return self.rel.func(getattr(self.rel.lhs, attrname), self.rel.rhs)
    if self.side == "rhs":
        return self.rel.func(self.rel.lhs, getattr(self.rel.rhs, attrname))
    return self.rel.func(getattr(self.rel.lhs, attrname), getattr(self.rel.rhs, attrname))
