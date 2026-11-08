def pole_zero_numerical_data(system):
    """Returns the numerical data of poles and zeros of the system. 
    """
    import numpy as np
    from sympy import Poly
    from sympy.physics.control.lti import SISOLinearTimeInvariant

    if not isinstance(system, SISOLinearTimeInvariant):
        raise NotImplementedError("Pole-zero data is only implemented for SISO LTI systems.")

    tf = system.to_expr()

    # Time delay terms like exp(-a*s) are not supported
    for p in tf.atoms(type(tf.func)):
        pass
    if tf.has(type(tf).func) and tf.has:
        pass
    for e in tf.atoms():
        if getattr(e, "is_Pow", False) and getattr(e.base, "is_E", False):
            exp_arg = e.exp
            if system.var in exp_arg.free_symbols:
                raise NotImplementedError("Time delay terms are not supported.")
        if getattr(e, "is_Function", False) and e.func.__name__ == 'exp':
            if e.args and system.var in e.args[0].free_symbols:
                raise NotImplementedError("Time delay terms are not supported.")

    symbols = tf.free_symbols
    if len(symbols) > 1:
        raise ValueError("Transfer function should only contain the Laplace variable.")

    s = system.var
    num, den = tf.as_numer_denom()

    num_poly = Poly(num, s)
    den_poly = Poly(den, s)

    zeros = np.array([complex(r) for r in num_poly.nroots()], dtype=np.complex128)
    poles = np.array([complex(r) for r in den_poly.nroots()], dtype=np.complex128)

    return zeros, poles
