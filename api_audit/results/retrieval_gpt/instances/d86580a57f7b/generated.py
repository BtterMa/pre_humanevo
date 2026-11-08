def _apply_attr(self, attrname):
    lhs = getattr(self.lhs(), attrname)
    rhs = getattr(self.rhs(), attrname)
    return self.__class__(lhs, rhs)
