def outer(a, b, /):
    a_value = a.value if hasattr(a, "value") else a
    b_value = b.value if hasattr(b, "value") else b

    a_unit = getattr(a, "unit", None)
    b_unit = getattr(b, "unit", None)

    result = __import__("numpy").outer(a_value, b_value)

    if a_unit is None and b_unit is None:
        unit = None
    elif a_unit is None:
        unit = b_unit
    elif b_unit is None:
        unit = a_unit
    else:
        unit = a_unit * b_unit

    return result, {}, unit, None
