def _apply_func(self, func, *args, **kwargs):
    lhs, rhs = self.rel.args
    if self.side in ("both", "lhs"):
        lhs = func(lhs, *args, **kwargs)
    if self.side in ("both", "rhs"):
        rhs = func(rhs, *args, **kwargs)
    return self.rel.func(lhs, rhs)
