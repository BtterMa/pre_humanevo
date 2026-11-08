def pole_zero_numerical_data(system):
    """Returns the numerical data of poles and zeros of the given system.

    Parameters
    ==========
    system : SISOLinearTimeInvariant
        The system for which the pole-zero data is to be computed.

    Raises
    ======
    NotImplementedError
        When a SISO LTI system is not passed.
        When time delay terms are present in the system.
    ValueError
        When more than one free symbol is present in the system.
        The only variable in the transfer function should be
        the variable of the Laplace transform.

    Returns
    =======
    tuple : (zeros, poles)
        zeros : NumPy array of complex numbers representing the zeros of the system.
        poles : NumPy array of complex numbers representing the poles of the system.
    """
    import numpy as np
    from sympy import Poly, I
    from sympy.core import Expr

    if not getattr(system, "is_SISO", False):
        raise NotImplementedError("Pole-zero data is only supported for SISO LTI systems.")

    var = getattr(system, "var", None)
    if var is None:
        raise NotImplementedError("Invalid LTI system: missing Laplace variable.")

    # Obtain transfer function expression
    if hasattr(system, "to_expr"):
        expr = system.to_expr()
    elif hasattr(system, "num") and hasattr(system, "den"):
        expr = system.num / system.den
    elif isinstance(system, Expr):
        expr = system
    else:
        raise NotImplementedError("Unsupported LTI system type for pole-zero computation.")

    free_symbols = set(expr.free_symbols)
    if len(free_symbols) > 1:
        raise ValueError("More than one free symbol found in the system.")
    if len(free_symbols) == 1 and var not in free_symbols:
        raise ValueError("The only variable in the transfer function should be the Laplace variable.")

    num, den = expr.as_numer_denom()

    # Disallow time-delay terms (e.g., exp(-s*T)) by requiring polynomial num/den in var.
    try:
        num_poly = Poly(num, var)
        den_poly = Poly(den, var)
    except Exception as exc:
        raise NotImplementedError("Time delay terms are not supported.") from exc

    if not num_poly.is_univariate or not den_poly.is_univariate:
        raise ValueError("The transfer function must be univariate in the Laplace variable.")

    zeros_sym = num_poly.nroots()
    poles_sym = den_poly.nroots()

    zeros = np.array([complex(z.evalf()) for z in zeros_sym], dtype=np.complex128)
    poles = np.array([complex(p.evalf()) for p in poles_sym], dtype=np.complex128)

    return zeros, poles
