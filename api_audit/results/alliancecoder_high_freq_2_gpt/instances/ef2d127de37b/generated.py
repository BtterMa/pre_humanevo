def outer(a, b, /):
    unit_a = getattr(a, "unit", None)
    unit_b = getattr(b, "unit", None)
    result_unit = unit_a * unit_b if unit_a is not None and unit_b is not None else None
    return a.view(), b.view(), {}, result_unit, None
