def fdiff(self, argindex=1):
    """
    Returns the first derivative of this function.
    """
    if argindex == 1:
        wrt, other = self.args
    elif argindex == 2:
        other, wrt = self.args
    else:
        raise ArgumentIndexError(self, argindex)
    return S.One/(S.One + exp(other-wrt))
