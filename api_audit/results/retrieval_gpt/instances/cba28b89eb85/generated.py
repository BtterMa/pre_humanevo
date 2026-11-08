def fdiff(self, argindex=1):
    """
    Returns the first derivative of this function.

    Parameters:
        argindex : int, optional
            Index specifying which variable to differentiate with respect to.

    Raises:
        ArgumentIndexError
            If the argument index is not valid for this function.

    Returns:
        expr
            The first derivative of the function.
    """
    if argindex == 1:
        return S.One/(self.args[0] + S.One)
    else:
        raise ArgumentIndexError(self, argindex)
