def _not_implemented_or_raise(self, function, types):
    # Our function helper or dispatcher found that the function does not
    # work with Distribution.  In principle, there may be another class that
    # knows what to do with us, for which we should return NotImplemented.
    # But if there is ndarray (or a non-Distribution subclass of it) around,
    # it quite likely coerces, so we should just break.
    if any(
        issubclass(t, np.ndarray) and not issubclass(t, Distribution) for t in types
    ):
        raise TypeError(
            f"the Distribution implementation cannot handle {function} "
            "with the given arguments."
        ) from None
    else:
        return NotImplemented
