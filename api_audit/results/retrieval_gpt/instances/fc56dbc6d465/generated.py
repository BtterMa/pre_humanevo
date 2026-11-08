def vector_integrate(field, *region):
    """Compute the integral of a vector/scalar field over a region or a set of parameters."""
    from sympy import Integral
    try:
        from sympy.vector import ParametricRegion
    except Exception:
        ParametricRegion = None

    if len(region) == 1 and ParametricRegion is not None and isinstance(region[0], ParametricRegion):
        reg = region[0]
        if hasattr(reg, "parameter_space"):
            return Integral(field, *reg.parameter_space)
        if hasattr(reg, "parameters") and hasattr(reg, "limits"):
            return Integral(field, *(zip(reg.parameters, reg.limits)))
        if hasattr(reg, "parameters"):
            return Integral(field, *reg.parameters)
        return Integral(field, *region)

    return Integral(field, *region)
