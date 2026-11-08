def _apply_Dedekind_criterion(T, p):
    """Apply the "Dedekind criterion" to test whether the order needs to be enlarged relative to a given prime *p*.

    Parameters:
        T : domain
            The domain of the order.
        p : int
            The prime number to test against.

    Returns:
        tuple
            A tuple ``(needs_enlargement, degree)`` where ``needs_enlargement`` is
            a boolean indicating whether the order should be enlarged at ``p``,
            and ``degree`` is the degree of the defining polynomial.
    """
    if p is None or int(p) <= 1:
        raise ValueError("p must be a prime integer greater than 1")
    p = int(p)

    # Try to retrieve the defining polynomial from common attribute names.
    poly = None
    for attr in ("polynomial", "poly", "minpoly", "f"):
        if hasattr(T, attr):
            poly = getattr(T, attr)
            break

    if poly is None:
        raise AttributeError("Unable to locate a defining polynomial on T")

    # Determine polynomial degree and integer coefficients (highest degree first).
    degree = None
    coeffs = None

    if hasattr(poly, "degree") and callable(getattr(poly, "degree")):
        degree = int(poly.degree())

    if hasattr(poly, "all_coeffs") and callable(getattr(poly, "all_coeffs")):
        coeffs = [int(c) for c in poly.all_coeffs()]
    elif hasattr(poly, "coeffs") and callable(getattr(poly, "coeffs")):
        c = list(poly.coeffs())
        if degree is None:
            degree = len(c) - 1
        coeffs = [int(x) for x in c]
    elif isinstance(poly, (list, tuple)):
        coeffs = [int(x) for x in poly]
        degree = len(coeffs) - 1

    if coeffs is None:
        raise TypeError("Unsupported polynomial representation")

    if degree is None:
        degree = len(coeffs) - 1

    if degree <= 0:
        return (False, degree)

    # Build reduced polynomial and its derivative mod p.
    f_mod = [c % p for c in coeffs]
    deriv_mod = [((degree - i) * f_mod[i]) % p for i in range(degree)]

    # If derivative is identically zero mod p, criterion signals enlargement.
    if all(c == 0 for c in deriv_mod):
        return (True, degree)

    # Compute gcd(f, f') over F_p by checking common roots in F_p.
    roots_f = set(_polynomial_congruence_prime(f_mod, p))
    roots_df = set(_polynomial_congruence_prime(deriv_mod + [0], p) if len(deriv_mod) == 1 else _polynomial_congruence_prime(deriv_mod, p))

    # Repeated roots modulo p -> not squarefree reduction -> enlargement needed.
    needs_enlargement = len(roots_f.intersection(roots_df)) > 0
    return (needs_enlargement, degree)
