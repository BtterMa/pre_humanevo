def field_isomorphism_pslq(a, b):
    from sympy import I, Integer, S
    from sympy.polys.numberfields.utilities import isolate
    from sympy.polys.numberfields.subfield import field_isomorphism_factor
    from sympy.polys.polyerrors import NotImplementedError as _SympyNotImplementedError

    if a.root.has(I) or b.root.has(I):
        raise NotImplementedError("PSLQ field isomorphism is not implemented for complex coefficients")

    n = a.degree()

    # Try increasing precision for reliable PSLQ reconstruction
    for prec in (30, 40, 60, 80, 100, 150, 200):
        try:
            coeffs = isolate(prec, b.root, a.root, n)
        except Exception:
            coeffs = None

        if coeffs is None:
            continue

        # normalize to plain python list of exact numbers when possible
        coeffs = [c if c is not None else S.Zero for c in coeffs]

        # Verify by falling back to exact factor check
        try:
            if field_isomorphism_factor(a, b, coeffs=coeffs):
                return coeffs
        except Exception:
            pass

    return None
