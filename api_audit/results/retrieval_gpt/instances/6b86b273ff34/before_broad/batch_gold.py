def equivalent_nonflat(self: _FlatFLRWMixinT) -> _FLRWT:
    # Create BoundArgument to handle args versus kwargs.
    # This also handles all errors from mismatched arguments
    ba = self._nonflat_cls_._init_signature.bind_partial(**self._init_arguments,
                                                         Ode0=self.Ode0)
    # Make new instance, respecting args vs kwargs
    inst = self._nonflat_cls_(*ba.args, **ba.kwargs)
    # Because of machine precision, make sure parameters exactly match
    for n in inst.__all_parameters__ + ("Ok0", ):
        setattr(inst, "_" + n, getattr(self, n))

    return inst
