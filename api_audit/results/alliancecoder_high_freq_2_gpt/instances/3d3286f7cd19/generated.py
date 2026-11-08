def eval(self, args, assumptions=True):
    """
    Performs evaluation of a binary relation with support for reflexivity and assumptions.
    """
    lhs, rhs = args

    if lhs == rhs:
        return self.reflexive

    handler = getattr(self, "handler", None)
    if handler is None:
        return None

    try:
        return handler(lhs, rhs, assumptions=assumptions)
    except TypeError:
        try:
            return handler(lhs, rhs, assumptions)
        except TypeError:
            try:
                return handler(lhs, rhs)
            except TypeError:
                return None
