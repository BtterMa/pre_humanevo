def _apply_func(self, func, *args, **kwargs):
    side = kwargs.pop('side', 'both')
    if side == 'lhs':
        return self.func(func, *args, **kwargs)
    if side == 'rhs':
        return self.rfunc(func, *args, **kwargs)
    if side == 'both':
        return self.bfunc(func, *args, **kwargs)
    raise ValueError("side must be one of 'lhs', 'rhs', or 'both'")
