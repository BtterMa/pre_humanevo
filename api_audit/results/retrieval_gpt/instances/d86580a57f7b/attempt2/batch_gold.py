def _apply_attr(self, attrname):
    lhs, rhs = self.rel.args
    if self.side in ("both", "lhs"):
        lhs = getattr(lhs, attrname)
    if self.side in ("both", "rhs"):
        rhs = getattr(rhs, attrname)
    return self.rel.func(lhs, rhs)
