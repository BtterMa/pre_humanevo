def fdiff(self, argindex=1):
    if argindex == 1:
        return self.func(self.args[0], self.args[1] + 1)
    raise ArgumentIndexError(self, argindex)
