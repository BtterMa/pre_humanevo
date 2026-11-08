def doit(
    self,
    deep: bool = True,
    evaluate : bool = True,
    **hints: Any,
) -> Expr:
    """Evaluate the expression defining the function.

    Parameters
    ==========

    deep : bool
        Whether ``doit`` should be recursively called. Default is ``True``.
    evaluate : bool.
        Whether the SymPy expression should be evaluated as it is
        constructed. If ``False``, then no constant folding will be
        conducted which will leave the expression in a more numerically-
        stable for values of ``l_T_tilde`` that correspond to a sensible
        operating range for a musculotendon. Default is ``True``.
    **kwargs : dict[str, Any]
        Additional keyword argument pairs to be recursively passed to
        ``doit``.

    """
    l_T_tilde, *constants = self.args
    if deep:
        hints['evaluate'] = evaluate
        l_T_tilde = l_T_tilde.doit(deep=deep, **hints)
        c0, c1, c2, c3 = [c.doit(deep=deep, **hints) for c in constants]
    else:
        c0, c1, c2, c3 = constants

    if evaluate:
        return c0 * exp(c3 * (l_T_tilde - c1)) - c2

    return c0 * exp(c3 * UnevaluatedExpr(l_T_tilde - c1)) - c2
