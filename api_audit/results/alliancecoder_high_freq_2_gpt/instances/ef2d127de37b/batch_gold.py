def outer(a, b, /):
    # maybe this one can be marked as subclass-safe in the near future ?
    # see https://github.com/numpy/numpy/pull/25101#discussion_r1419879122
    a, b = _as_quantities(a, b)
    return (a.view(np.ndarray), b.view(np.ndarray)), {}, a.unit * b.unit, None
