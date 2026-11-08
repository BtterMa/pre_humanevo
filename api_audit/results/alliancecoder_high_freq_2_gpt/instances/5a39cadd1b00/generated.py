def fdiff(self, argindex=1):
    """
    Derivative of the function with respect to a single argument.
    """
    if argindex == 1:
        return 1 / self.args[0]
    raise ArgumentIndexError(self, argindex)
