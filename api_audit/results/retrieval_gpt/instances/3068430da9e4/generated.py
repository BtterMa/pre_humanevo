def field_isomorphism_factor(a, b):
    """Construct field isomorphism via factorization.

    Parameters:
        a : object
            An object containing a minpoly attribute.
        b : object
            An object containing an extension attribute.

    Returns:
        list or None
            A list of coefficients representing the field isomorphism if found; otherwise, None.
    """
    try:
        _, factors = factor_list(a.minpoly, extension=b)
    except Exception:
        return None

    for f, _ in factors:
        try:
            if f.degree() == 1:
                coeffs = f.rep.TC().to_sympy_list()
                d, terms = len(coeffs) - 1, []

                for i, coeff in enumerate(coeffs):
                    terms.append(coeff * b.root ** (d - i))

                root = Add(*terms)

                if (a.root - root).evalf(chop=True) == 0:
                    return coeffs

                if (a.root + root).evalf(chop=True) == 0:
                    return [-c for c in coeffs]
        except Exception:
            continue

    return None
