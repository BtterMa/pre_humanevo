def fdiff(self, argindex=1):
    """Derivative of the function with respect to a single argument.

    Parameters
    ==========

    argindex : int
        The index of the function's arguments with respect to which the
        derivative should be taken. Argument indexes start at ``1``.
        Default is ``1``.

    """
    l_M_tilde, c0, c1 = self.args
    if argindex == 1:
        return c1*exp(c1*UnevaluatedExpr(l_M_tilde - 1)/c0)/(c0*(exp(c1) - 1))
    elif argindex == 2:
        return (
            -c1*exp(c1*UnevaluatedExpr(l_M_tilde - 1)/c0)
            *UnevaluatedExpr(l_M_tilde - 1)/(c0**2*(exp(c1) - 1))
        )
    elif argindex == 3:
        return (
            -exp(c1)*(-1 + exp(c1*UnevaluatedExpr(l_M_tilde - 1)/c0))/(exp(c1) - 1)**2
            + exp(c1*UnevaluatedExpr(l_M_tilde - 1)/c0)*(l_M_tilde - 1)/(c0*(exp(c1) - 1))
        )

    raise ArgumentIndexError(self, argindex)
