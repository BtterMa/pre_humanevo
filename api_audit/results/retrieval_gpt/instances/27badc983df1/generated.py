def doit(self, deep: bool = True, evaluate: bool = True, **hints: Any) -> Expr:
    """
    Evaluate the expression defining the function.

    Parameters
    ==========

    deep : bool
        Whether ``doit`` should be recursively called. Default is ``True``.
    evaluate : bool
        Whether the SymPy expression should be evaluated as it is constructed.
        If ``False``, then no constant folding will be conducted which will
        leave the expression in a more numerically-stable form for values of
        ``l_T_tilde`` that correspond to a sensible operating range for a
        musculotendon. Default is ``True``.
    **kwargs : dict[str, Any]
        Additional keyword argument pairs to be recursively passed to ``doit``.

    Returns
    =======

    Expr
        The evaluated expression.
    """
    if deep:
        hints["evaluate"] = evaluate
        args = [arg.doit(deep=deep, **hints) if hasattr(arg, "doit") else arg for arg in self.args]
    else:
        args = list(self.args)

    if len(args) == 1:
        return self.func(args[0], evaluate=evaluate)
    return self.func(*args, evaluate=evaluate)
