def _print_And(self, expr):
    "Logical And printer"
    return "{}({}.asarray([{}]), axis=0)".format(
        self._module_format(self._module + ".all"),
        self._module_format(self._module),
        ",".join(self._print(i) for i in expr.args),
    )
