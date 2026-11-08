def vector_integrate(field, *region):
    """Compute the integral of a vector/scalar field over a region or set of parameters. """
    from sympy.vector.integrals import ParametricIntegral
    from sympy.integrals.integrals import Integral
    from sympy.geometry import Curve
    from sympy.vector.parametricregion import ParametricRegion

    if len(region) == 1:
        r = region[0]
        if isinstance(r, (ParametricRegion, Curve)):
            return ParametricIntegral(field, r)
    return Integral(field, *region)
