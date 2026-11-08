def field_isomorphism_factor(a, b):
    """Construct field isomorphism via factorization."""

    minpoly = a.minpoly
    ext = b.ext

    try:
        factors = minpoly.rep.factor_list()[1]
    except Exception:
        return None

    for factor, _ in factors:
        if factor.degree() == 1:
            coeffs = factor.all_coeffs()
            if len(coeffs) == 2 and coeffs[0] != 0:
                root = -coeffs[1] / coeffs[0]
                try:
                    image = ext.field.to_number_field(root)
                    return image.rep.to_list()
                except Exception:
                    try:
                        return root.rep.to_list()
                    except Exception:
                        try:
                            return [root]
                        except Exception:
                            return None

    return None
