def equivalent_nonflat(self: _FlatFLRWMixinT) -> _FLRWT:
    """Create an instance of a non-flat cosmology equivalent to the current flat cosmology instance. Parameters and attributes are copied over, ensuring exact parameter matching."""
    from inspect import signature
    nonflat = self._nonflat_cls_
    sig = signature(nonflat)

    # Build a kwargs mapping from current cosmology parameters.
    # For flat cosmologies, non-flat equivalent expects Ode0 explicitly.
    kwargs = {name: getattr(self, name) for name in self.__parameters__}
    kwargs["Ode0"] = self.Ode0

    # Add cosmology metadata / name if accepted by the target constructor.
    if "name" in sig.parameters:
        kwargs["name"] = self.name
    if "meta" in sig.parameters:
        kwargs["meta"] = self.meta.copy() if self.meta is not None else None

    # Bind against target signature so argument errors are raised consistently.
    ba = sig.bind_partial(**kwargs)
    ba.apply_defaults()

    # Construct respecting positional-vs-keyword style from BoundArguments.
    new = nonflat(*ba.args, **ba.kwargs)

    # Ensure exact parameter match (except curvature, which is the defining difference).
    for p in self.__parameters__:
        if p == "Ode0":
            continue
        if getattr(new, p) != getattr(self, p):
            raise RuntimeError(
                f"non-flat equivalent parameter mismatch for {p!r}: "
                f"{getattr(new, p)!r} != {getattr(self, p)!r}"
            )

    return new
