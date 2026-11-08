def fdiff(self, argindex=1):
    """
    Derivative of the function with respect to a single argument.

    Parameters:
    argindex : int
        The index of the function's arguments with respect to which the derivative
        should be taken. Argument indexes start at ``1``. Default is ``1``.

    Raises:
    ArgumentIndexError
        If the provided `argindex` is invalid for the function.

    Returns:
    expr
        The derivative of the function with respect to the specified argument.
    """
    if argindex == 1:
        return 1 / self.args[0]
    raise ArgumentIndexError(self, argindex)
