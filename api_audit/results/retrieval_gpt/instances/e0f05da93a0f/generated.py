def eqsimp(eq, **kwargs):
    """Simplify relational equations and return a canonical form by rearranging arguments and signs."""
    try:
        from sympy.core.relational import Relational
    except Exception:
        Relational = None

    if Relational is not None and not isinstance(eq, Relational):
        return eq

    measure = kwargs.get("measure", lambda x: x.count_ops() if hasattr(x, "count_ops") else 1)
    ratio = kwargs.get("ratio", 1)

    def _canonical(rel):
        lhs = rel.lhs
        rhs = rel.rhs
        try:
            if lhs == rhs:
                return rel.func(lhs, rhs)
        except Exception:
            pass

        try:
            diff = lhs - rhs
            if hasattr(diff, "expand"):
                diff = diff.expand()
            if hasattr(diff, "simplify"):
                diff = diff.simplify()
            if hasattr(diff, "as_coeff_Add"):
                c, rest = diff.as_coeff_Add()
                if c:
                    lhs2 = rest
                    rhs2 = -c
                    return rel.func(lhs2, rhs2)
        except Exception:
            pass

        try:
            if measure(rel.func(lhs, rhs)) <= ratio * measure(rel):
                return rel.func(lhs, rhs)
        except Exception:
            pass

        return rel

    try:
        simplified = _canonical(eq)
    except Exception:
        simplified = eq

    return simplified
