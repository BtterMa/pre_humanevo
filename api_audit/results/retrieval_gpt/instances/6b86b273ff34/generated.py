def equivalent_nonflat(self: _FlatFLRWMixinT) -> _FLRWT:
    """Create an equivalent non-flat cosmology from this flat cosmology."""
    kwargs = dict(self._init_arguments)

    # Ensure the non-flat parameter is present and matches exactly.
    if "Ode0" in self.__all_parameters__:
        kwargs["Ode0"] = 1 - self.Om0 - self.Ok0

    ba = self._init_signature.bind_partial(**kwargs)
    return self.__class__(*ba.args, **ba.kwargs)
